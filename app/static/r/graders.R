# ==============================================================================
# R-OJ Graders: 6 built-in grading modes for R exercises
# ==============================================================================

`%||%` <- function(a, b) if (!is.null(a)) a else b

normalize_text <- function(txt, strip_trailing = TRUE) {
  if (is.null(txt) || length(txt) == 0) return("")
  s <- paste(txt, collapse = "\n")
  s <- gsub("\r\n", "\n", s, fixed = TRUE)
  s <- gsub("\r", "\n", s, fixed = TRUE)
  if (strip_trailing) {
    lines <- strsplit(s, "\n", fixed = TRUE)[[1]]
    lines <- sub("[ \t]+$", "", lines)
    s <- trimws(paste(lines, collapse = "\n"), which = "both")
  }
  s
}

# 1. Exact Output Grader -------------------------------------------------------
grade_exact_output <- function(stdout_text, cfg) {
  strip_ws <- isTRUE(cfg$strip_whitespace %||% TRUE)
  actual <- normalize_text(stdout_text, strip_trailing = strip_ws)
  expected <- normalize_text(cfg$expected %||% "", strip_trailing = strip_ws)

  if (identical(actual, expected)) {
    return(list(
      passed = TRUE,
      message = "Kết quả đầu ra khớp chính xác!",
      details = list(mode = "exact_output")
    ))
  }
  list(
    passed = FALSE,
    message = "Đầu ra (stdout) chưa khớp với kết quả mong đợi.",
    details = list(
      mode = "exact_output",
      expected_preview = substr(expected, 1, 500),
      actual_preview = substr(actual, 1, 500)
    )
  )
}

# 2. Numeric Tolerance Grader --------------------------------------------------
grade_numeric_tolerance <- function(user_env, cfg) {
  var_name <- cfg$var %||% "ans"
  tol <- as.numeric(cfg$tolerance %||% 1e-4)

  if (!exists(var_name, envir = user_env, inherits = FALSE)) {
    return(list(
      passed = FALSE,
      message = sprintf("Không tìm thấy biến `%s`. Hãy gán kết quả vào biến `%s`.", var_name, var_name),
      details = list(mode = "numeric_tolerance", missing_var = var_name)
    ))
  }

  actual <- get(var_name, envir = user_env, inherits = FALSE)
  if (!is.numeric(actual) && !is.logical(actual)) {
    return(list(
      passed = FALSE,
      message = sprintf("Biến `%s` phải là số/vector số (hiện nhận kiểu `%s`).", var_name, paste(class(actual), collapse = "/")),
      details = list(mode = "numeric_tolerance", actual_class = paste(class(actual), collapse = "/"))
    ))
  }

  if (!is.null(cfg$expected_r)) {
    ref_env <- if (exists(".roj_make_env", mode = "function")) .roj_make_env() else new.env(parent = globalenv())
    expected <- eval(parse(text = cfg$expected_r), envir = ref_env)
  } else {
    expected <- unlist(cfg$expected, use.names = TRUE)
    expected <- suppressWarnings(as.numeric(expected))
  }

  actual_num <- as.numeric(actual)
  expected_num <- as.numeric(expected)

  if (length(actual_num) != length(expected_num)) {
    return(list(
      passed = FALSE,
      message = sprintf("Độ dài vector `%s` không khớp: nhận %d phần tử, mong đợi %d.", var_name, length(actual_num), length(expected_num)),
      details = list(mode = "numeric_tolerance", actual_len = length(actual_num), expected_len = length(expected_num))
    ))
  }

  if (isTRUE(cfg$check_names)) {
    if (!identical(names(actual), names(expected))) {
      return(list(
        passed = FALSE,
        message = sprintf("Tên các phần tử (names) của `%s` không khớp.", var_name),
        details = list(mode = "numeric_tolerance", expected_names = names(expected), actual_names = names(actual))
      ))
    }
  }

  na_act <- is.na(actual_num)
  na_exp <- is.na(expected_num)
  if (!identical(na_act, na_exp)) {
    return(list(
      passed = FALSE,
      message = sprintf("Vị trí giá trị NA trong `%s` không khớp với đáp án.", var_name),
      details = list(mode = "numeric_tolerance")
    ))
  }

  valid <- !na_exp
  if (any(valid)) {
    diffs <- abs(actual_num[valid] - expected_num[valid])
    max_diff <- max(diffs)
    if (is.na(max_diff) || max_diff > tol) {
      idx <- which(valid)[which.max(diffs)]
      return(list(
        passed = FALSE,
        message = sprintf(
          "Giá trị `%s` sai lệch vượt ngưỡng (tol = %g). Tại vị trí %d: nhận %g, mong đợi %g.",
          var_name, tol, idx, actual_num[idx], expected_num[idx]
        ),
        details = list(mode = "numeric_tolerance", max_diff = max_diff, tolerance = tol)
      ))
    }
  }

  list(
    passed = TRUE,
    message = sprintf("Chính xác! Biến `%s` đạt trong ngưỡng sai số %g.", var_name, tol),
    details = list(mode = "numeric_tolerance", tolerance = tol)
  )
}

# 3. DataFrame Comparison Grader -----------------------------------------------
load_expected_df <- function(cfg, hidden_dir) {
  if (!is.null(cfg$expected_rds) && nzchar(cfg$expected_rds)) {
    rds_path <- file.path(hidden_dir, cfg$expected_rds)
    return(readRDS(rds_path))
  }
  if (!is.null(cfg$expected_r) && nzchar(cfg$expected_r)) {
    ref_env <- if (exists(".roj_make_env", mode = "function")) .roj_make_env() else new.env(parent = globalenv())
    return(eval(parse(text = cfg$expected_r), envir = ref_env))
  }
  if (!is.null(cfg$expected_rows)) {
    return(as.data.frame(cfg$expected_rows, stringsAsFactors = FALSE))
  }
  stop("Thiếu cấu hình expected_r / expected_rds / expected_rows cho dataframe grader.")
}

grade_dataframe <- function(user_env, cfg, hidden_dir) {
  var_name <- cfg$var %||% "ans"
  tol <- as.numeric(cfg$tolerance %||% 1e-4)
  ignore_col_order <- isTRUE(cfg$ignore_col_order %||% FALSE)
  ignore_row_order <- isTRUE(cfg$ignore_row_order %||% FALSE)
  strict_factor <- isTRUE(cfg$strict_factor %||% FALSE)
  check_ungrouped <- isTRUE(cfg$check_ungrouped %||% FALSE)

  if (!exists(var_name, envir = user_env, inherits = FALSE)) {
    return(list(
      passed = FALSE,
      message = sprintf("Không tìm thấy bảng kết quả `%s`. Hãy gán kết quả vào biến `%s`.", var_name, var_name),
      details = list(mode = "dataframe", missing_var = var_name)
    ))
  }

  actual <- get(var_name, envir = user_env, inherits = FALSE)
  if (!is.data.frame(actual)) {
    return(list(
      passed = FALSE,
      message = sprintf("Biến `%s` phải là data.frame hoặc tibble (hiện nhận `%s`).", var_name, paste(class(actual), collapse = "/")),
      details = list(mode = "dataframe")
    ))
  }

  if (check_ungrouped && inherits(actual, "grouped_df")) {
    return(list(
      passed = FALSE,
      message = sprintf("Bảng `%s` vẫn còn trạng thái grouped_df. Hãy thêm `.groups = \"drop\"` hoặc `ungroup()`.", var_name),
      details = list(mode = "dataframe", grouped = TRUE)
    ))
  }

  expected <- load_expected_df(cfg, hidden_dir)
  act_df <- as.data.frame(actual, stringsAsFactors = FALSE)
  exp_df <- as.data.frame(expected, stringsAsFactors = FALSE)

  if (ncol(act_df) != ncol(exp_df)) {
    return(list(
      passed = FALSE,
      message = sprintf("Số cột không khớp: nhận %d cột (%s), mong đợi %d cột (%s).",
                        ncol(act_df), paste(names(act_df), collapse = ", "),
                        ncol(exp_df), paste(names(exp_df), collapse = ", ")),
      details = list(mode = "dataframe", actual_cols = names(act_df), expected_cols = names(exp_df))
    ))
  }

  missing_cols <- setdiff(names(exp_df), names(act_df))
  extra_cols <- setdiff(names(act_df), names(exp_df))
  if (length(missing_cols) > 0 || length(extra_cols) > 0) {
    return(list(
      passed = FALSE,
      message = sprintf("Tên cột không khớp. Thiếu: [%s]; Thừa: [%s].",
                        paste(missing_cols, collapse = ", "),
                        paste(extra_cols, collapse = ", ")),
      details = list(mode = "dataframe", missing_cols = missing_cols, extra_cols = extra_cols)
    ))
  }

  if (!ignore_col_order && !identical(names(act_df), names(exp_df))) {
    return(list(
      passed = FALSE,
      message = sprintf("Thứ tự cột không khớp. Nhận: [%s], mong đợi: [%s].",
                        paste(names(act_df), collapse = ", "),
                        paste(names(exp_df), collapse = ", ")),
      details = list(mode = "dataframe")
    ))
  }
  act_df <- act_df[, names(exp_df), drop = FALSE]

  if (nrow(act_df) != nrow(exp_df)) {
    return(list(
      passed = FALSE,
      message = sprintf("Số dòng không khớp: nhận %d dòng, mong đợi %d dòng.", nrow(act_df), nrow(exp_df)),
      details = list(mode = "dataframe", actual_rows = nrow(act_df), expected_rows = nrow(exp_df))
    ))
  }

  if (ignore_row_order && nrow(act_df) > 1) {
    key_act <- do.call(order, lapply(act_df, function(x) if (is.numeric(x)) round(x, 6) else as.character(x)))
    key_exp <- do.call(order, lapply(exp_df, function(x) if (is.numeric(x)) round(x, 6) else as.character(x)))
    act_df <- act_df[key_act, , drop = FALSE]
    exp_df <- exp_df[key_exp, , drop = FALSE]
  }

  for (col in names(exp_df)) {
    a <- act_df[[col]]
    e <- exp_df[[col]]

    if (is.numeric(e)) {
      if (!is.numeric(a)) {
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` phải có kiểu số (numeric), hiện nhận `%s`.", col, class(a)[1]),
          details = list(mode = "dataframe", column = col)
        ))
      }
      na_a <- is.na(a); na_e <- is.na(e)
      if (!identical(na_a, na_e)) {
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` có vị trí NA không khớp với đáp án.", col),
          details = list(mode = "dataframe", column = col)
        ))
      }
      ok <- !na_e
      if (any(ok)) {
        diffs <- abs(as.numeric(a[ok]) - as.numeric(e[ok]))
        if (any(is.na(diffs)) || max(diffs) > tol) {
          bad_i <- which(ok)[which(diffs > tol)[1]]
          return(list(
            passed = FALSE,
            message = sprintf("Cột `%s` sai tại dòng %d: nhận %g, mong đợi %g.", col, bad_i, a[bad_i], e[bad_i]),
            details = list(mode = "dataframe", column = col, row = bad_i)
          ))
        }
      }
    } else if (inherits(e, "Date") || inherits(e, "POSIXt")) {
      if (!(inherits(a, "Date") || inherits(a, "POSIXt"))) {
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` phải có kiểu ngày/giờ (Date/POSIXct), hiện nhận `%s`.", col, class(a)[1]),
          details = list(mode = "dataframe", column = col)
        ))
      }
      a_chr <- as.character(a); e_chr <- as.character(e)
      if (!identical(a_chr, e_chr)) {
        bad_i <- which((is.na(a_chr) != is.na(e_chr)) | (!is.na(a_chr) & a_chr != e_chr))[1]
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` sai tại dòng %d: nhận '%s', mong đợi '%s'.", col, bad_i, a_chr[bad_i], e_chr[bad_i]),
          details = list(mode = "dataframe", column = col, row = bad_i)
        ))
      }
    } else if (is.logical(e)) {
      if (!is.logical(a)) {
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` phải có kiểu logical (TRUE/FALSE), hiện nhận `%s`.", col, class(a)[1]),
          details = list(mode = "dataframe", column = col)
        ))
      }
      if (!identical(a, e)) {
        bad_i <- which((is.na(a) != is.na(e)) | (!is.na(a) & a != e))[1]
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` sai tại dòng %d: nhận %s, mong đợi %s.", col, bad_i, as.character(a[bad_i]), as.character(e[bad_i])),
          details = list(mode = "dataframe", column = col, row = bad_i)
        ))
      }
    } else {
      if (strict_factor && is.factor(e)) {
        if (!is.factor(a)) {
          return(list(
            passed = FALSE,
            message = sprintf("Cột `%s` phải có kiểu factor.", col),
            details = list(mode = "dataframe", column = col)
          ))
        }
        if (!identical(levels(a), levels(e))) {
          return(list(
            passed = FALSE,
            message = sprintf("Thứ tự levels của factor `%s` không khớp. Nhận: [%s], mong đợi: [%s].",
                              col, paste(levels(a), collapse = ", "), paste(levels(e), collapse = ", ")),
            details = list(mode = "dataframe", column = col)
          ))
        }
      }
      a_chr <- as.character(a); e_chr <- as.character(e)
      if (!identical(a_chr, e_chr)) {
        bad_i <- which((is.na(a_chr) != is.na(e_chr)) | (!is.na(a_chr) & a_chr != e_chr))[1]
        return(list(
          passed = FALSE,
          message = sprintf("Cột `%s` sai tại dòng %d: nhận '%s', mong đợi '%s'.", col, bad_i, a_chr[bad_i], e_chr[bad_i]),
          details = list(mode = "dataframe", column = col, row = bad_i)
        ))
      }
    }
  }

  list(
    passed = TRUE,
    message = sprintf("Chính xác! Bảng `%s` (%d dòng × %d cột) khớp hoàn toàn.", var_name, nrow(act_df), ncol(act_df)),
    details = list(mode = "dataframe", rows = nrow(act_df), cols = ncol(act_df))
  )
}

# 4. ggplot2 Structural Grader -------------------------------------------------
detect_layer_tags <- function(layer) {
  geom_cls <- class(layer$geom)[1]
  stat_cls <- class(layer$stat)[1]
  pos_cls  <- class(layer$position)[1]
  tags <- c(geom_cls)
  if (geom_cls == "GeomBar" && stat_cls == "StatBin") tags <- c(tags, "histogram", "GeomHistogram")
  if (geom_cls == "GeomBar" && stat_cls == "StatCount") tags <- c(tags, "bar")
  if (geom_cls == "GeomCol") tags <- c(tags, "col", "bar")
  if (geom_cls == "GeomPoint" && pos_cls == "PositionJitter") tags <- c(tags, "jitter", "GeomJitter")
  if (geom_cls == "GeomPoint") tags <- c(tags, "point")
  if (geom_cls == "GeomSmooth") tags <- c(tags, "smooth")
  if (geom_cls == "GeomLine") tags <- c(tags, "line")
  if (geom_cls == "GeomBoxplot") tags <- c(tags, "boxplot")
  if (geom_cls == "GeomViolin") tags <- c(tags, "violin")
  if (geom_cls == "GeomDensity") tags <- c(tags, "density")
  if (geom_cls == "GeomText") tags <- c(tags, "text")
  if (geom_cls == "GeomVline") tags <- c(tags, "vline")
  if (geom_cls == "GeomHline") tags <- c(tags, "hline")
  if (geom_cls == "GeomSegment") tags <- c(tags, "segment")
  if (geom_cls == "GeomArea") tags <- c(tags, "area")
  if (geom_cls == "GeomTile") tags <- c(tags, "tile")
  unique(tags)
}

collect_all_mappings <- function(p) {
  out <- list()
  add_map <- function(m) {
    if (is.null(m) || length(m) == 0) return()
    for (nm in names(m)) {
      key <- if (nm == "colour") "color" else nm
      expr_txt <- tryCatch(rlang::as_label(m[[nm]]), error = function(e) deparse(m[[nm]])[1])
      out[[key]] <<- unique(c(out[[key]], expr_txt))
    }
  }
  add_map(p$mapping)
  for (ly in p$layers) add_map(ly$mapping)
  out
}

grade_ggplot <- function(user_env, cfg) {
  var_name <- cfg$var %||% "p"
  if (!exists(var_name, envir = user_env, inherits = FALSE)) {
    return(list(
      passed = FALSE,
      message = sprintf("Không tìm thấy biểu đồ `%s`. Hãy gán đối tượng ggplot vào biến `%s`.", var_name, var_name),
      details = list(mode = "ggplot", missing_var = var_name)
    ))
  }

  p <- get(var_name, envir = user_env, inherits = FALSE)
  if (!inherits(p, "ggplot")) {
    return(list(
      passed = FALSE,
      message = sprintf("Biến `%s` không phải đối tượng ggplot (hiện là `%s`).", var_name, paste(class(p), collapse = "/")),
      details = list(mode = "ggplot")
    ))
  }

  gb <- tryCatch(ggplot2::ggplot_build(p), error = function(e) e)
  if (inherits(gb, "error")) {
    return(list(
      passed = FALSE,
      message = sprintf("Biểu đồ `%s` gặp lỗi khi dựng (ggplot_build): %s", var_name, conditionMessage(gb)),
      details = list(mode = "ggplot")
    ))
  }

  checks <- list()
  failures <- character(0)

  # Check geoms
  all_layer_tags <- unique(unlist(lapply(p$layers, detect_layer_tags)))
  req_geoms <- unlist(cfg$required_geoms)
  if (length(req_geoms) > 0) {
    for (g in req_geoms) {
      # Support OR alternatives separated by "|" e.g. "bar|col"
      alts <- strsplit(g, "|", fixed = TRUE)[[1]]
      ok <- any(alts %in% all_layer_tags)
      checks[[paste0("geom:", g)]] <- ok
      if (!ok) {
        failures <- c(failures, sprintf("Thiếu lớp hình học (geom): %s (hiện có: %s)", g, paste(all_layer_tags, collapse = ", ")))
      }
    }
  }

  # Check mappings
  all_maps <- collect_all_mappings(p)
  req_maps <- cfg$required_mappings
  if (!is.null(req_maps) && length(req_maps) > 0) {
    for (aes_name in names(req_maps)) {
      key <- if (aes_name == "colour") "color" else aes_name
      expected_pat <- as.character(req_maps[[aes_name]])
      vals <- all_maps[[key]]
      ok <- !is.null(vals) && any(grepl(expected_pat, vals, fixed = FALSE))
      checks[[paste0("aes:", key)]] <- ok
      if (!ok) {
        found_str <- if (is.null(vals)) "chưa ánh xạ" else paste(vals, collapse = ", ")
        failures <- c(failures, sprintf("Ánh xạ `aes(%s = ...)` cần chứa '%s' (hiện tại: %s)", key, expected_pat, found_str))
      }
    }
  }

  # Check layer parameters (e.g., smooth method = lm, position = dodge/fill)
  if (!is.null(cfg$smooth_method)) {
    smooth_layers <- Filter(function(ly) class(ly$geom)[1] == "GeomSmooth", p$layers)
    ok <- any(vapply(smooth_layers, function(ly) identical(as.character(ly$stat_params$method), as.character(cfg$smooth_method)), logical(1)))
    checks[["smooth_method"]] <- ok
    if (!ok) failures <- c(failures, sprintf("`geom_smooth()` cần đặt `method = \"%s\"`.", cfg$smooth_method))
  }

  if (!is.null(cfg$required_position)) {
    pos_classes <- vapply(p$layers, function(ly) tolower(class(ly$position)[1]), character(1))
    target_pos <- tolower(cfg$required_position)
    ok <- any(grepl(target_pos, pos_classes, fixed = TRUE))
    checks[["position"]] <- ok
    if (!ok) failures <- c(failures, sprintf("Cần đặt `position = \"%s\"` trên lớp geom.", cfg$required_position))
  }

  # Check facets
  if (!is.null(cfg$required_facet_type)) {
    ok <- inherits(p$facet, cfg$required_facet_type)
    checks[["facet_type"]] <- ok
    if (!ok) failures <- c(failures, sprintf("Cần chia ô bằng %s.", cfg$required_facet_type))
  }
  if (!is.null(cfg$required_facet_vars)) {
    f_vars <- unique(c(
      names(p$facet$params$facets),
      names(p$facet$params$rows),
      names(p$facet$params$cols)
    ))
    req_fvars <- unlist(cfg$required_facet_vars)
    ok <- all(req_fvars %in% f_vars)
    checks[["facet_vars"]] <- ok
    if (!ok) failures <- c(failures, sprintf("Facet cần dùng biến: %s (hiện có: %s).", paste(req_fvars, collapse = ", "), paste(f_vars, collapse = ", ")))
  }

  # Check scales (e.g., x_log10, y_log10, color_brewer, color_viridis, fill_viridis, color_manual)
  req_scales <- unlist(cfg$required_scales)
  if (length(req_scales) > 0) {
    scales_list <- p$scales$scales
    for (sc_req in req_scales) {
      ok <- FALSE
      for (sc in scales_list) {
        aes_sc <- sc$aesthetics
        tr_name <- if (!is.null(sc$trans)) sc$trans$name else ""
        sc_cls <- paste(class(sc), collapse = " ")
        if (sc_req == "x_log10" && ("x" %in% aes_sc) && grepl("log-10", tr_name)) ok <- TRUE
        if (sc_req == "y_log10" && ("y" %in% aes_sc) && grepl("log-10", tr_name)) ok <- TRUE
        if (sc_req == "color_brewer" && ("colour" %in% aes_sc) && grepl("ScaleDiscrete", sc_cls)) ok <- TRUE
        if (sc_req == "fill_brewer" && ("fill" %in% aes_sc) && grepl("ScaleDiscrete", sc_cls)) ok <- TRUE
        if (sc_req == "color_viridis" && ("colour" %in% aes_sc) && !is.null(sc$palette)) ok <- TRUE
        if (sc_req == "fill_viridis" && ("fill" %in% aes_sc) && !is.null(sc$palette)) ok <- TRUE
        if (sc_req == "color_manual" && ("colour" %in% aes_sc) && grepl("Manual|Discrete", sc_cls)) ok <- TRUE
        if (sc_req == "fill_manual" && ("fill" %in% aes_sc) && grepl("Manual|Discrete", sc_cls)) ok <- TRUE
      }
      checks[[paste0("scale:", sc_req)]] <- ok
      if (!ok) failures <- c(failures, sprintf("Thiếu scale yêu cầu: %s.", sc_req))
    }
  }

  # Check coord
  if (!is.null(cfg$required_coord)) {
    ok <- inherits(p$coordinates, cfg$required_coord)
    checks[["coord"]] <- ok
    if (!ok) failures <- c(failures, sprintf("Cần sử dụng hệ tọa độ `%s`.", cfg$required_coord))
  }

  # Check labs (title, x, y, subtitle, caption)
  req_labs <- unlist(cfg$required_labs)
  if (length(req_labs) > 0) {
    for (lb in req_labs) {
      val <- p$labels[[lb]]
      ok <- !is.null(val) && nzchar(trimws(as.character(val)))
      checks[[paste0("lab:", lb)]] <- ok
      if (!ok) failures <- c(failures, sprintf("Thiếu nhãn `%s` trong `labs()`.", lb))
    }
  }

  # Check theme
  if (!is.null(cfg$required_theme)) {
    th_req <- cfg$required_theme
    th <- p$theme
    ok <- FALSE
    if (th_req == "minimal") {
      pb <- ggplot2::calc_element("panel.background", th)
      pbd <- ggplot2::calc_element("panel.border", th)
      ok <- inherits(pb, "element_blank") && inherits(pbd, "element_blank")
    } else if (th_req == "bw") {
      pbd <- ggplot2::calc_element("panel.border", th)
      pb <- ggplot2::calc_element("panel.background", th)
      ok <- inherits(pbd, "element_rect") && !inherits(pb, "element_blank")
    } else if (th_req == "classic") {
      pg <- ggplot2::calc_element("panel.grid.major", th)
      al <- ggplot2::calc_element("axis.line", th)
      ok <- inherits(pg, "element_blank") && inherits(al, "element_line")
    } else if (th_req == "legend_none") {
      ok <- identical(th$legend.position, "none")
    } else {
      ok <- length(th) > 0
    }
    checks[[paste0("theme:", th_req)]] <- ok
    if (!ok) failures <- c(failures, sprintf("Chưa áp dụng theme yêu cầu: `%s`.", th_req))
  }

  # Check data row count if specified (e.g., filtered dataset before ggplot)
  if (!is.null(cfg$expected_data_rows)) {
    n_rows <- if (is.data.frame(p$data)) nrow(p$data) else 0
    ok <- (n_rows == as.integer(cfg$expected_data_rows))
    checks[["data_rows"]] <- ok
    if (!ok) failures <- c(failures, sprintf("Dữ liệu đưa vào ggplot cần có %d dòng (hiện có %d dòng).", as.integer(cfg$expected_data_rows), n_rows))
  }

  if (length(failures) == 0) {
    return(list(
      passed = TRUE,
      message = "Biểu đồ ggplot2 đạt tất cả tiêu chí cấu trúc (geoms, mappings, labels/scales/theme)!",
      details = list(mode = "ggplot", checks = checks)
    ))
  }

  list(
    passed = FALSE,
    message = paste(failures, collapse = " | "),
    details = list(mode = "ggplot", checks = checks, failures = failures)
  )
}

# 5. Machine Learning Metrics Grader -------------------------------------------
extract_predictions <- function(obj, task) {
  if (is.data.frame(obj)) {
    if (task == "classification" && ".pred_class" %in% names(obj)) return(obj[[".pred_class"]])
    if (".pred" %in% names(obj)) return(obj[[".pred"]])
    if (ncol(obj) == 1) return(obj[[1]])
  }
  obj
}

grade_ml_metrics <- function(user_env, cfg, hidden_dir) {
  var_name <- cfg$var %||% "pred"
  task <- cfg$task %||% "regression"  # regression | classification
  metric_name <- tolower(cfg$metric %||% if (task == "regression") "rmse" else "accuracy")
  threshold <- as.numeric(cfg$threshold)
  op <- cfg$op %||% if (metric_name %in% c("rmse", "mae")) "<=" else ">="

  if (!exists(var_name, envir = user_env, inherits = FALSE)) {
    return(list(
      passed = FALSE,
      message = sprintf("Không tìm thấy biến dự đoán `%s`. Hãy gán vector/tibble dự đoán vào `%s`.", var_name, var_name),
      details = list(mode = "ml_metrics", missing_var = var_name)
    ))
  }

  raw_pred <- get(var_name, envir = user_env, inherits = FALSE)
  pred <- extract_predictions(raw_pred, task)

  labels_file <- file.path(hidden_dir, cfg$labels_file %||% "test_labels.csv")
  if (!file.exists(labels_file)) {
    return(list(passed = FALSE, message = "Thiếu file nhãn kiểm thử (lỗi cấu hình bài).", details = list(mode = "ml_metrics")))
  }
  labels_df <- utils::read.csv(labels_file, stringsAsFactors = FALSE)
  label_col <- cfg$label_col %||% names(labels_df)[1]
  truth <- labels_df[[label_col]]

  if (length(pred) != length(truth)) {
    return(list(
      passed = FALSE,
      message = sprintf("Số lượng dự đoán không khớp tập test: nhận %d, mong đợi %d.", length(pred), length(truth)),
      details = list(mode = "ml_metrics", actual_len = length(pred), expected_len = length(truth))
    ))
  }
  if (any(is.na(pred))) {
    return(list(
      passed = FALSE,
      message = sprintf("Dự đoán `%s` chứa %d giá trị NA. Hãy xử lý dữ liệu thiếu trước khi dự đoán.", var_name, sum(is.na(pred))),
      details = list(mode = "ml_metrics", na_count = sum(is.na(pred)))
    ))
  }

  metrics <- list()
  if (task == "regression") {
    p_num <- suppressWarnings(as.numeric(pred))
    t_num <- as.numeric(truth)
    if (any(is.na(p_num))) {
      return(list(passed = FALSE, message = "Dự đoán hồi quy phải là số (numeric).", details = list(mode = "ml_metrics")))
    }
    err <- t_num - p_num
    rmse <- sqrt(mean(err^2))
    mae <- mean(abs(err))
    ss_res <- sum(err^2)
    ss_tot <- sum((t_num - mean(t_num))^2)
    r2 <- if (ss_tot > 0) 1 - ss_res / ss_tot else 0
    metrics <- list(rmse = round(rmse, 4), mae = round(mae, 4), r2 = round(r2, 4))
  } else {
    p_chr <- as.character(pred)
    t_chr <- as.character(truth)
    acc <- mean(p_chr == t_chr)
    pos_class <- cfg$positive_class %||% sort(unique(t_chr))[1]
    tp <- sum(p_chr == pos_class & t_chr == pos_class)
    fp <- sum(p_chr == pos_class & t_chr != pos_class)
    fn <- sum(p_chr != pos_class & t_chr == pos_class)
    prec <- if ((tp + fp) > 0) tp / (tp + fp) else 0
    rec  <- if ((tp + fn) > 0) tp / (tp + fn) else 0
    f1   <- if ((prec + rec) > 0) 2 * prec * rec / (prec + rec) else 0
    metrics <- list(
      accuracy = round(acc, 4),
      precision = round(prec, 4),
      recall = round(rec, 4),
      f1 = round(f1, 4),
      positive_class = pos_class
    )
  }

  score <- as.numeric(metrics[[metric_name]])
  passed <- if (op == "<=") score <= threshold else score >= threshold
  msg <- sprintf(
    "%s: %s = %.4f (yêu cầu %s %.4f).",
    if (passed) "Đạt yêu cầu ML" else "Chưa đạt ngưỡng ML",
    toupper(metric_name), score, op, threshold
  )
  list(passed = passed, message = msg, details = list(mode = "ml_metrics", metrics = metrics, target_metric = metric_name, threshold = threshold, op = op))
}

# 6. Custom Checker Grader -----------------------------------------------------
grade_custom_checker <- function(user_env, stdout_text, checker_path, hidden_dir) {
  if (!nzchar(checker_path) || !file.exists(checker_path)) {
    return(list(passed = FALSE, message = "Không tìm thấy file checker.R của bài tập.", details = list(mode = "custom_checker")))
  }
  checker_env <- new.env(parent = globalenv())
  sys.source(checker_path, envir = checker_env)
  if (!exists("check", envir = checker_env, inherits = FALSE) || !is.function(checker_env$check)) {
    return(list(passed = FALSE, message = "File checker.R phải định nghĩa hàm `check(user_env, stdout, hidden_dir)`.", details = list(mode = "custom_checker")))
  }
  res <- checker_env$check(user_env = user_env, stdout = stdout_text, hidden_dir = hidden_dir)
  list(
    passed = isTRUE(res$passed),
    message = as.character(res$message %||% if (isTRUE(res$passed)) "Passed!" else "Failed!"),
    details = res$details %||% list(mode = "custom_checker")
  )
}

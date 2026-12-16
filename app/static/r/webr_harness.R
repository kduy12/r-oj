# ==============================================================================
# R-OJ webR Harness — Browser-side execution & grading wrapper
# Reuses graders.R directly inside WebAssembly (webR)
# ==============================================================================

Sys.setenv(VROOM_THREADS = "1")
options(readr.num_threads = 1L)

.roj_tidyverse_core <- c(
  "tibble", "dplyr", "tidyr", "readr", "purrr",
  "stringr", "forcats", "lubridate", "ggplot2"
)

# Creates an isolated evaluation environment with a lightweight library(tidyverse) shim
# so users and expected_r scripts can write library(tidyverse) without installing heavy
# unused meta-package dependencies (rvest, xml2, haven, readxl, httr, etc.) in WASM.
.roj_make_env <- function() {
  env <- new.env(parent = globalenv())
  env$library <- function(package, ..., character.only = FALSE) {
    pkg_name <- if (character.only) {
      as.character(package)[1]
    } else {
      as.character(substitute(package))[1]
    }
    if (identical(pkg_name, "tidyverse")) {
      installed <- rownames(utils::installed.packages())
      loaded <- character(0)
      for (p in .roj_tidyverse_core) {
        if (p %in% installed) {
          suppressPackageStartupMessages(
            base::library(p, character.only = TRUE, quietly = TRUE, warn.conflicts = FALSE)
          )
          loaded <- c(loaded, p)
        }
      }
      return(invisible(loaded))
    }
    if (character.only) {
      base::library(pkg_name, ..., character.only = TRUE)
    } else {
      base::library(pkg_name, ..., character.only = TRUE)
    }
  }
  env$require <- function(package, ..., character.only = FALSE) {
    pkg_name <- if (character.only) {
      as.character(package)[1]
    } else {
      as.character(substitute(package))[1]
    }
    if (identical(pkg_name, "tidyverse")) {
      env$library("tidyverse", character.only = TRUE)
      return(invisible(TRUE))
    }
    base::require(pkg_name, ..., character.only = TRUE)
  }
  env
}

.roj_truncate <- function(s, max_chars = 65536L) {
  if (is.null(s) || length(s) == 0) return("")
  txt <- paste(s, collapse = "\n")
  if (nchar(txt, type = "bytes") > max_chars) {
    txt <- paste0(substr(txt, 1, max_chars), "\n... [output truncated]")
  }
  txt
}

.roj_run <- function(work_dir, hidden_dir, spec_path, solution_path, checker_path, mode, out_path) {
  old_wd <- getwd()
  on.exit(setwd(old_wd), add = TRUE)
  setwd(work_dir)

  spec <- jsonlite::fromJSON(spec_path, simplifyVector = TRUE)
  grader_type <- spec$grader_type %||% "exact_output"
  cfg <- spec$grader_config %||% list()

  user_env <- .roj_make_env()
  runtime_error <- NULL

  stdout_file <- tempfile(pattern = "stdout_", fileext = ".txt")
  stderr_file <- tempfile(pattern = "stderr_", fileext = ".txt")
  out_con <- file(stdout_file, open = "wt", encoding = "UTF-8")
  err_con <- file(stderr_file, open = "wt", encoding = "UTF-8")

  start_time <- proc.time()[["elapsed"]]
  sink(out_con, type = "output")
  sink(err_con, type = "message")

  tryCatch(
    {
      sys.source(solution_path, envir = user_env, keep.source = FALSE)
    },
    error = function(e) {
      runtime_error <<- conditionMessage(e)
    }
  )

  sink(type = "message")
  sink(type = "output")
  close(out_con)
  close(err_con)

  elapsed_ms <- as.integer(round((proc.time()[["elapsed"]] - start_time) * 1000))
  stdout_text <- .roj_truncate(readLines(stdout_file, warn = FALSE, encoding = "UTF-8"))
  stderr_text <- .roj_truncate(readLines(stderr_file, warn = FALSE, encoding = "UTF-8"))
  unlink(c(stdout_file, stderr_file))

  # Collect environment variable summary (exclude our library/require shims)
  user_vars <- setdiff(ls(user_env), c("library", "require"))
  env_summary <- list()
  table_preview <- ""
  for (nm in user_vars) {
    val <- get(nm, envir = user_env, inherits = FALSE)
    cls <- class(val)[1]
    info <- if (is.data.frame(val)) {
      sprintf("%s [%d × %d]", cls, nrow(val), ncol(val))
    } else if (is.matrix(val)) {
      sprintf("matrix [%d × %d]", nrow(val), ncol(val))
    } else if (is.function(val)) {
      "function"
    } else if (inherits(val, "ggplot")) {
      sprintf("ggplot (%d layers)", length(val$layers))
    } else {
      sprintf("%s (len %d)", cls, length(val))
    }
    env_summary[[nm]] <- info
  }

  # Provide quick preview of `ans` table in Run mode when learner didn't print it
  if (is.null(runtime_error) && identical(mode, "run") && exists("ans", envir = user_env, inherits = FALSE)) {
    ans_val <- get("ans", envir = user_env, inherits = FALSE)
    if (is.data.frame(ans_val)) {
      table_preview <- paste(utils::capture.output(print(utils::head(ans_val, 10))), collapse = "\n")
    }
  }

  # Render ggplot object onto webR canvas (captured automatically by shelter.captureR)
  has_plot <- FALSE
  if (is.null(runtime_error)) {
    plot_obj <- NULL
    preferred_var <- cfg$var %||% "p"
    if (exists(preferred_var, envir = user_env, inherits = FALSE)) {
      cand <- get(preferred_var, envir = user_env, inherits = FALSE)
      if (inherits(cand, "ggplot")) plot_obj <- cand
    }
    if (is.null(plot_obj)) {
      for (nm in user_vars) {
        cand <- get(nm, envir = user_env, inherits = FALSE)
        if (inherits(cand, "ggplot")) {
          plot_obj <- cand
          break
        }
      }
    }
    if (!is.null(plot_obj)) {
      tryCatch(
        {
          print(plot_obj)
          has_plot <- TRUE
        },
        error = function(e) NULL
      )
    }
  }

  if (!is.null(runtime_error)) {
    res <- list(
      verdict = "RE",
      message = paste("Lỗi thực thi R:", runtime_error),
      details = list(error = runtime_error, env_vars = env_summary),
      runtime_ms = elapsed_ms,
      stdout = stdout_text,
      stderr = stderr_text,
      table_preview = "",
      has_plot = FALSE
    )
    jsonlite::write_json(res, path = out_path, auto_unbox = TRUE, null = "null", na = "null")
    return(invisible(TRUE))
  }

  if (identical(mode, "run")) {
    res <- list(
      verdict = "RUN",
      message = "Chạy thử thành công trên webR!",
      details = list(env_vars = env_summary),
      runtime_ms = elapsed_ms,
      stdout = stdout_text,
      stderr = stderr_text,
      table_preview = table_preview,
      has_plot = has_plot
    )
    jsonlite::write_json(res, path = out_path, auto_unbox = TRUE, null = "null", na = "null")
    return(invisible(TRUE))
  }

  # Submit mode: run exact same graders from graders.R
  grade_res <- tryCatch(
    {
      switch(
        grader_type,
        "exact_output"      = grade_exact_output(stdout_text, cfg),
        "numeric_tolerance" = grade_numeric_tolerance(user_env, cfg),
        "dataframe"         = grade_dataframe(user_env, cfg, hidden_dir),
        "ggplot"            = grade_ggplot(user_env, cfg),
        "ml_metrics"        = grade_ml_metrics(user_env, cfg, hidden_dir),
        "custom_checker"    = grade_custom_checker(user_env, stdout_text, checker_path, hidden_dir),
        list(passed = FALSE, message = paste("Không hỗ trợ grader_type:", grader_type), details = list())
      )
    },
    error = function(e) {
      list(passed = FALSE, message = paste("Lỗi nội bộ khi chấm bài:", conditionMessage(e)), details = list(grader_error = TRUE))
    }
  )

  verdict <- if (isTRUE(grade_res$passed)) "AC" else if (isTRUE(grade_res$details$grader_error)) "SE" else "WA"
  grade_res$details$env_vars <- env_summary

  res <- list(
    verdict = verdict,
    message = grade_res$message,
    details = grade_res$details,
    runtime_ms = elapsed_ms,
    stdout = stdout_text,
    stderr = stderr_text,
    table_preview = table_preview,
    has_plot = has_plot
  )
  jsonlite::write_json(res, path = out_path, auto_unbox = TRUE, null = "null", na = "null")
  invisible(TRUE)
}

"""Topic 07: Lập Trình Hàm & purrr (35 problems: R231 - R265)."""
from seed.packs import custom_prob, df_prob, num_prob

TOPIC = "07. Lập Trình Hàm & purrr"
DS_SALES = "vn_sales"


def build_problems() -> list[dict]:
    return [
        # --- Part 1: Writing Functions, Defaults, ..., Validation, {{ }} (R231 - R242) ---
        custom_prob(
            "R231", "Viết hàm thuần tính doanh thu có tham số mặc định", TOPIC, "easy",
            "Viết hàm `tinh_doanh_thu(so_luong, don_gia, giam_gia = 0)` trả về `so_luong * don_gia * (1 - giam_gia)`. Hàm phải hoạt động tốt cho cả số đơn và vector số.",
            "tinh_doanh_thu <- function(so_luong, don_gia, giam_gia = 0) {\n  # Code của bạn\n}\n",
            "tinh_doanh_thu <- function(so_luong, don_gia, giam_gia = 0) {\n  so_luong * don_gia * (1 - giam_gia)\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("tinh_doanh_thu", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `tinh_doanh_thu`."))
  f <- get("tinh_doanh_thu", envir = user_env)
  if (abs(f(10, 200) - 2000) > 1e-6) return(list(passed = FALSE, message = "Sai kết quả với giam_gia mặc định = 0."))
  if (abs(f(10, 200, 0.1) - 1800) > 1e-6) return(list(passed = FALSE, message = "Sai kết quả khi giam_gia = 0.1."))
  if (!isTRUE(all.equal(f(c(2, 4), c(100, 50), 0.2), c(160, 160)))) return(list(passed = FALSE, message = "Hàm chưa hỗ trợ đầu vào dạng vector."))
  list(passed = TRUE, message = "Hàm tinh_doanh_thu() chính xác!")
}
""",
            hint="Biểu thức cuối cùng của hàm tự động là giá trị trả về.",
        ),
        custom_prob(
            "R232", "Viết hàm chuẩn hóa Min-Max kèm xử lý NA và trường hợp hằng số", TOPIC, "easy",
            "Viết hàm `chuan_hoa_01(x)` chuẩn hóa vector số `x` về đoạn `[0, 1]` theo công thức `(x - min(x, na.rm=TRUE)) / (max(x, na.rm=TRUE) - min(x, na.rm=TRUE))`. Nếu `max == min` (mọi phần tử giống nhau), trả về vector toàn `0` có cùng độ dài với `x`.",
            "chuan_hoa_01 <- function(x) {\n  # Code của bạn\n}\n",
            "chuan_hoa_01 <- function(x) {\n  rng <- range(x, na.rm = TRUE)\n  if (rng[2] == rng[1]) return(rep(0, length(x)))\n  (x - rng[1]) / (rng[2] - rng[1])\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("chuan_hoa_01", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `chuan_hoa_01`."))
  f <- get("chuan_hoa_01", envir = user_env)
  if (!isTRUE(all.equal(f(c(10, 20, 30)), c(0, 0.5, 1)))) return(list(passed = FALSE, message = "Sai với c(10, 20, 30)."))
  res_na <- f(c(0, NA, 10))
  if (!is.na(res_na[2]) || abs(res_na[1]) > 1e-6 || abs(res_na[3] - 1) > 1e-6) return(list(passed = FALSE, message = "Chưa xử lý đúng NA."))
  if (!isTRUE(all.equal(f(c(5, 5, 5)), c(0, 0, 0)))) return(list(passed = FALSE, message = "Sai trường hợp mọi phần tử bằng nhau."))
  list(passed = TRUE, message = "Hàm chuan_hoa_01() vượt qua mọi test case!")
}
""",
            hint="Dùng `range(x, na.rm = TRUE)` và kiểm tra `if (rng[2] == rng[1]) return(rep(0, length(x)))`.",
        ),
        custom_prob(
            "R233", "Truyền tiếp tham số bằng dấu ba chấm ... (Ellipsis)", TOPIC, "easy",
            "Viết hàm `thong_ke_trung_tam(x, ...)` trả về vector có tên `c(mean = mean(x, ...), median = median(x, ...))` để người gọi có thể truyền thêm `na.rm = TRUE` hoặc `trim = 0.1` qua `...`.",
            "thong_ke_trung_tam <- function(x, ...) {\n  # Dùng ...\n}\n",
            "thong_ke_trung_tam <- function(x, ...) {\n  c(mean = mean(x, ...), median = median(x, ...))\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("thong_ke_trung_tam", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `thong_ke_trung_tam`."))
  f <- get("thong_ke_trung_tam", envir = user_env)
  r1 <- f(c(1, 2, 100, NA), na.rm = TRUE)
  if (!identical(names(r1), c("mean", "median"))) return(list(passed = FALSE, message = "Vector trả về cần có tên `mean` và `median`."))
  if (abs(r1["mean"] - 103/3) > 1e-4 || abs(r1["median"] - 2) > 1e-4) return(list(passed = FALSE, message = "Sai kết quả khi truyền na.rm = TRUE."))
  r2 <- f(c(1, 2, NA))
  if (!all(is.na(r2))) return(list(passed = FALSE, message = "Khi không truyền na.rm = TRUE, kết quả với NA phải là NA."))
  list(passed = TRUE, message = "Truyền tham số ... hoạt động chuẩn!")
}
""",
            hint="Chuyển tiếp `...` vào cả `mean(x, ...)` và `median(x, ...)`.",
        ),
        custom_prob(
            "R234", "Kiểm tra đầu vào bằng stop() có thông báo rõ ràng", TOPIC, "easy",
            "Viết hàm `tinh_bmi(can_nang, chieu_cao)` (kg và mét). Nếu `can_nang <= 0` hoặc `chieu_cao <= 0` hoặc một trong hai không phải số (`!is.numeric(...)`), hàm phải gọi `stop(..., call. = FALSE)`. Ngược lại trả về `can_nang / chieu_cao^2`.",
            "tinh_bmi <- function(can_nang, chieu_cao) {\n  # Kiểm tra đầu vào rồi tính BMI\n}\n",
            'tinh_bmi <- function(can_nang, chieu_cao) {\n  if (!is.numeric(can_nang) || !is.numeric(chieu_cao)) stop("Dau vao phai la so", call. = FALSE)\n  if (any(can_nang <= 0) || any(chieu_cao <= 0)) stop("Can nang va chieu cao phai duong", call. = FALSE)\n  can_nang / (chieu_cao^2)\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("tinh_bmi", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `tinh_bmi`."))
  f <- get("tinh_bmi", envir = user_env)
  if (abs(f(60, 1.65) - 60 / 1.65^2) > 1e-4) return(list(passed = FALSE, message = "Sai công thức BMI."))
  e1 <- tryCatch({ f(-5, 1.7); FALSE }, error = function(e) TRUE)
  e2 <- tryCatch({ f("60", 1.7); FALSE }, error = function(e) TRUE)
  if (!e1 || !e2) return(list(passed = FALSE, message = "Hàm phải gọi stop() khi đầu vào âm hoặc không phải số."))
  list(passed = TRUE, message = "Kiểm tra đầu vào bằng stop() chính xác!")
}
""",
            hint="Kiểm tra `!is.numeric(...)` trước rồi kiểm tra `<= 0` và phát lỗi bằng `stop(..., call. = FALSE)`.",
        ),
        custom_prob(
            "R235", "Viết hàm dùng dplyr với kỹ thuật Embracing {{ }}", TOPIC, "medium",
            "*(Kỹ thuật trọng tâm Bài 7)* Viết hàm `tom_tat_nhom(df, nhom, bien)` nhận vào data frame `df`, tên cột phân nhóm trần `nhom` và tên cột số trần `bien` (unquoted). Dùng `{{ nhom }}` và `{{ bien }}` để trả về bảng gồm 3 cột: cột nhóm, `n = n()`, `tb = mean({{ bien }}, na.rm = TRUE)`.",
            "library(dplyr)\ntom_tat_nhom <- function(df, nhom, bien) {\n  # Dùng {{ nhom }} và {{ bien }}\n}\n",
            "library(dplyr)\ntom_tat_nhom <- function(df, nhom, bien) {\n  df |> summarise(n = n(), tb = mean({{ bien }}, na.rm = TRUE), .by = {{ nhom }})\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("tom_tat_nhom", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `tom_tat_nhom`."))
  f <- get("tom_tat_nhom", envir = user_env)
  res <- f(mtcars, cyl, mpg)
  if (!is.data.frame(res) || nrow(res) != 3) return(list(passed = FALSE, message = "Kết quả với (mtcars, cyl, mpg) phải có 3 dòng."))
  if (!all(c("cyl", "n", "tb") %in% names(res))) return(list(passed = FALSE, message = "Thiếu cột cyl, n, hoặc tb."))
  v4 <- res$tb[res$cyl == 4]
  if (abs(v4 - mean(mtcars$mpg[mtcars$cyl == 4])) > 1e-4) return(list(passed = FALSE, message = "Sai giá trị trung bình cho cyl == 4."))
  list(passed = TRUE, message = "Kỹ thuật embracing {{ }} hoạt động chuẩn xác!")
}
""",
            hint="Bọc tên cột truyền vào bằng hai dấu ngoặc nhọn: `{{ nhom }}` và `{{ bien }}`.",
        ),
        custom_prob(
            "R236", "Viết hàm lọc top-N theo cột biến động với {{ }}", TOPIC, "medium",
            "Viết hàm `lay_top_n(df, bien, n = 5)` dùng `dplyr::slice_max({{ bien }}, n = n, with_ties = FALSE)` để trả về `n` dòng có giá trị `bien` lớn nhất.",
            "library(dplyr)\nlay_top_n <- function(df, bien, n = 5) {\n  # Code của bạn\n}\n",
            "library(dplyr)\nlay_top_n <- function(df, bien, n = 5) {\n  df |> slice_max({{ bien }}, n = n, with_ties = FALSE)\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("lay_top_n", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `lay_top_n`."))
  f <- get("lay_top_n", envir = user_env)
  r <- f(mtcars, hp, n = 3)
  if (!is.data.frame(r) || nrow(r) != 3) return(list(passed = FALSE, message = "Phải trả về đúng 3 dòng."))
  if (r$hp[1] != max(mtcars$hp)) return(list(passed = FALSE, message = "Dòng đầu tiên phải có hp lớn nhất."))
  list(passed = TRUE, message = "Hàm lay_top_n() chính xác!")
}
""",
            hint="Dùng `df |> slice_max({{ bien }}, n = n, with_ties = FALSE)`.",
        ),
        custom_prob(
            "R237", "Viết hàm đặt tên cột động bằng toán tử Walrus (:=)", TOPIC, "hard",
            "Viết hàm `them_ty_trong(df, bien)` dùng `dplyr` tạo thêm một cột mới có tên tự động là `ty_trong_<tên_biến>` (dùng `\"ty_trong_{{ bien }}\" := {{ bien }} / sum({{ bien }}, na.rm = TRUE)`).",
            "library(dplyr)\nthem_ty_trong <- function(df, bien) {\n  # Dùng := trong mutate()\n}\n",
            'library(dplyr)\nthem_ty_trong <- function(df, bien) {\n  df |> mutate("ty_trong_{{ bien }}" := {{ bien }} / sum({{ bien }}, na.rm = TRUE))\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("them_ty_trong", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `them_ty_trong`."))
  f <- get("them_ty_trong", envir = user_env)
  d <- data.frame(x = c(10, 30, 60))
  res <- f(d, x)
  if (!"ty_trong_x" %in% names(res)) return(list(passed = FALSE, message = "Không tìm thấy cột động `ty_trong_x`."))
  if (!isTRUE(all.equal(res$ty_trong_x, c(0.1, 0.3, 0.6)))) return(list(passed = FALSE, message = "Giá trị tỷ trọng chưa đúng."))
  list(passed = TRUE, message = "Đặt tên cột động bằng := thành công!")
}
""",
            hint="Trong tidyverse, dùng toán tử `:=` khi tên cột bên trái chứa nội suy `{{ bien }}`.",
        ),
        custom_prob(
            "R238", "Viết hàm đếm ngoại lai theo quy tắc 1.5 * IQR", TOPIC, "medium",
            "Viết hàm `dem_ngoai_lai(x)` nhận vector số `x` (bỏ `NA`), tính `Q1`, `Q3`, `IQR = Q3 - Q1`, và trả về số lượng phần tử nhỏ hơn `Q1 - 1.5 * IQR` hoặc lớn hơn `Q3 + 1.5 * IQR`.",
            "dem_ngoai_lai <- function(x) {\n  # Tính Q1, Q3, IQR và đếm ngoại lai\n}\n",
            "dem_ngoai_lai <- function(x) {\n  x <- x[!is.na(x)]\n  q <- quantile(x, probs = c(0.25, 0.75))\n  iqr <- q[2] - q[1]\n  sum(x < (q[1] - 1.5 * iqr) | x > (q[2] + 1.5 * iqr))\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("dem_ngoai_lai", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `dem_ngoai_lai`."))
  f <- get("dem_ngoai_lai", envir = user_env)
  if (f(c(10, 11, 12, 13, 14, 15, 100, NA)) != 1) return(list(passed = FALSE, message = "Sai với vector có 1 ngoại lai (100)."))
  if (f(1:10) != 0) return(list(passed = FALSE, message = "Sai với 1:10 (phải là 0)."))
  list(passed = TRUE, message = "Hàm dem_ngoai_lai() chính xác!")
}
""",
            hint="Dùng `quantile(x, c(0.25, 0.75), na.rm = TRUE)`.",
        ),
        custom_prob(
            "R239", "Viết hàm đọc và kiểm tra cột bắt buộc trong tệp CSV", TOPIC, "medium",
            "Viết hàm `doc_ban_hang(path)` đọc tệp CSV bằng `readr::read_csv(path, show_col_types = FALSE)`. Kiểm tra tệp phải có đủ 5 cột bắt buộc `c('ngay', 'chi_nhanh', 'san_pham', 'so_luong', 'don_gia')`; nếu thiếu cột nào thì gọi `stop(..., call. = FALSE)`. Nếu đủ cột, thêm cột `doanh_thu = so_luong * don_gia` và trả về bảng.",
            "library(readr)\nlibrary(dplyr)\ndoc_ban_hang <- function(path) {\n  # Code của bạn\n}\n",
            'library(readr)\nlibrary(dplyr)\ndoc_ban_hang <- function(path) {\n  df <- read_csv(path, show_col_types = FALSE)\n  req <- c("ngay", "chi_nhanh", "san_pham", "so_luong", "don_gia")\n  thieu <- setdiff(req, names(df))\n  if (length(thieu) > 0) stop("Thieu cot: ", paste(thieu, collapse = ", "), call. = FALSE)\n  df |> mutate(doanh_thu = so_luong * don_gia)\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("doc_ban_hang", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `doc_ban_hang`."))
  f <- get("doc_ban_hang", envir = user_env)
  ok_df <- f("data/ban_hang_01.csv")
  if (!is.data.frame(ok_df) || !"doanh_thu" %in% names(ok_df) || nrow(ok_df) != 5)
    return(list(passed = FALSE, message = "Đọc file hợp lệ ban_hang_01.csv chưa đúng."))
  err_caught <- tryCatch({ f("data/ban_hang_05_loi.csv"); FALSE }, error = function(e) TRUE)
  if (!err_caught) return(list(passed = FALSE, message = "File lỗi thiếu cột ban_hang_05_loi.csv phải phát sinh lỗi bằng stop()."))
  list(passed = TRUE, message = "Hàm kiểm tra schema CSV chính xác!")
}
""",
            hint="Dùng `setdiff(req, names(df))` để phát hiện cột bị thiếu rồi gọi `stop(..., call. = FALSE)`.",
            dataset=DS_SALES,
        ),
        custom_prob(
            "R240", "Viết hàm đệ quy tính giai thừa có kiểm tra đầu vào", TOPIC, "easy",
            "Viết hàm `giai_thua(n)` tính `n!` bằng đệ quy (hoặc vòng lặp), với `giai_thua(0) == 1`. Nếu `n < 0`, gọi `stop()`.",
            "giai_thua <- function(n) {\n  # Code của bạn\n}\n",
            'giai_thua <- function(n) {\n  if (n < 0) stop("n phai >= 0", call. = FALSE)\n  if (n <= 1) return(1)\n  n * giai_thua(n - 1)\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("giai_thua", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `giai_thua`."))
  f <- get("giai_thua", envir = user_env)
  if (f(0) != 1 || f(5) != 120 || f(7) != 5040) return(list(passed = FALSE, message = "Sai giá trị giai thừa."))
  if (!tryCatch({ f(-1); FALSE }, error = function(e) TRUE)) return(list(passed = FALSE, message = "n < 0 phải báo lỗi."))
  list(passed = TRUE, message = "Hàm giai_thua() chính xác!")
}
""",
            hint="Trường hợp cơ sở `if (n <= 1) return(1)`, bước đệ quy `n * giai_thua(n - 1)`.",
        ),
        custom_prob(
            "R241", "Viết hàm Closure (Hàm trả về hàm) tính lũy thừa bậc k", TOPIC, "medium",
            "Viết hàm nhà máy `tao_luy_thua(k)` nhận số mũ `k` và **trả về một hàm mới** `function(x) x^k`. Ví dụ `binh_phuong <- tao_luy_thua(2)` thì `binh_phuong(5)` trả về `25`.",
            "tao_luy_thua <- function(k) {\n  # Trả về function(x)\n}\n",
            "tao_luy_thua <- function(k) {\n  force(k)\n  function(x) x^k\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("tao_luy_thua", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `tao_luy_thua`."))
  f <- get("tao_luy_thua", envir = user_env)
  sq <- f(2); cb <- f(3)
  if (!is.function(sq) || sq(5) != 25 || cb(3) != 27) return(list(passed = FALSE, message = "Closure trả về chưa chính xác."))
  list(passed = TRUE, message = "Function factory (Closure) hoạt động chuẩn!")
}
""",
            hint="Gọi `force(k)` trước `function(x) x^k` là thói quen tốt khi viết function factory trong R.",
        ),
        custom_prob(
            "R242", "Viết hàm kiểm tra chuỗi đối xứng (Palindrome)", TOPIC, "medium",
            "Viết hàm `la_doi_xung(s)` nhận một chuỗi `s`, bỏ khoảng trắng & không phân biệt hoa thường, trả về `TRUE` nếu đọc xuôi và ngược giống nhau (vd `'Madam'`, `'nurses run'`), ngược lại `FALSE`.",
            "la_doi_xung <- function(s) {\n  # Code của bạn\n}\n",
            'la_doi_xung <- function(s) {\n  clean <- tolower(gsub("\\\\s+", "", s))\n  chars <- strsplit(clean, "")[[1]]\n  identical(chars, rev(chars))\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("la_doi_xung", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `la_doi_xung`."))
  f <- get("la_doi_xung", envir = user_env)
  if (!isTRUE(f("Madam")) || !isTRUE(f("nurses run")) || isTRUE(f("hello")))
    return(list(passed = FALSE, message = "Kết quả kiểm tra chuỗi đối xứng chưa đúng."))
  list(passed = TRUE, message = "Hàm la_doi_xung() chính xác!")
}
""",
            hint="Xóa khoảng trắng bằng `gsub('\\\\s+', '', tolower(s))` rồi tách ký tự bằng `strsplit(..., '')[[1]]` và so với `rev()`.",
        ),
        # --- Part 2: purrr::map*, map2*, pmap*, imap*, list_rbind (R243 - R256) ---
        num_prob(
            "R243", "Tính trung bình các cột số của mtcars bằng map_dbl()", TOPIC, "easy",
            "Dùng `purrr::map_dbl()` tính trung bình (`mean`) của tất cả các cột trong `mtcars` và gán vector số có tên vào `ans`.",
            "library(purrr)\nans <- numeric(0)",
            "library(purrr)\nans <- map_dbl(mtcars, mean)",
            check_names=True,
            hint="Vì `data.frame` là list các cột, `map_dbl(mtcars, mean)` duyệt qua từng cột và trả về vector `double`.",
        ),
        num_prob(
            "R244", "Dùng map_dbl() với hàm ẩn danh \\(x) xử lý NA", TOPIC, "easy",
            "Dùng `purrr::map_dbl()` và cú pháp hàm ẩn danh `\\(x)` tính trung vị (`median(..., na.rm = TRUE)`) của tất cả các cột trong `airquality`. Gán vào `ans`.",
            "library(purrr)\nans <- numeric(0)",
            "library(purrr)\nans <- map_dbl(airquality, \\(x) median(x, na.rm = TRUE))",
            check_names=True,
            hint="Dùng `map_dbl(airquality, \\(x) median(x, na.rm = TRUE))`.",
        ),
        num_prob(
            "R245", "Đếm số giá trị phân biệt mỗi cột bằng map_int()", TOPIC, "easy",
            "Dùng `purrr::map_int()` kết hợp `dplyr::n_distinct` đếm số giá trị duy nhất của từng cột trong `ggplot2::mpg`. Gán vector số nguyên có tên vào `ans`.",
            "library(tidyverse)\nans <- integer(0)",
            "library(tidyverse)\nans <- map_int(mpg, n_distinct)",
            check_names=True,
            hint="Dùng `map_int(mpg, n_distinct)` (nhớ nạp `tidyverse` hoặc `ggplot2` để có bảng `mpg`).",
        ),
        custom_prob(
            "R246", "Lấy tên kiểu dữ liệu từng cột bằng map_chr()", TOPIC, "easy",
            "Dùng `purrr::map_chr(iris, \\(x) class(x)[1])` lấy tên kiểu dữ liệu đầu tiên của mỗi cột trong `iris` và gán vào `ans`.",
            "library(purrr)\nans <- character(0)",
            "library(purrr)\nans <- map_chr(iris, \\(x) class(x)[1])",
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- purrr::map_chr(iris, \\(x) class(x)[1])
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = "Vector kiểu dữ liệu chưa khớp."))
  list(passed = TRUE, message = "map_chr() chính xác!")
}
""",
            hint="Dùng `map_chr(iris, \\(x) class(x)[1])`.",
        ),
        num_prob(
            "R247", "Kiểm tra cột chứa NA bằng map_lgl()", TOPIC, "easy",
            "Dùng `purrr::map_lgl(airquality, \\(x) any(is.na(x)))` tìm số lượng cột trong `airquality` có chứa ít nhất một `NA`, rồi gán tổng số cột đó (`sum(...)`) vào `ans`.",
            "library(purrr)\nans <- 0",
            "library(purrr)\nans <- sum(map_lgl(airquality, \\(x) any(is.na(x))))",
            hint="Dùng `sum(map_lgl(airquality, anyNA))`.",
        ),
        num_prob(
            "R248", "Lặp song song 2 đầu vào bằng map2_dbl()", TOPIC, "easy",
            "Cho danh sách giá `gia <- list(c(10, 20), c(5, 15, 25), c(100, 200))` và danh sách trọng số `w <- list(c(0.3, 0.7), c(0.2, 0.5, 0.3), c(0.6, 0.4))`. Dùng `purrr::map2_dbl(gia, w, weighted.mean)` tính trung bình có trọng số cho từng cặp. Gán vào `ans`.",
            "library(purrr)\ngia <- list(c(10, 20), c(5, 15, 25), c(100, 200))\nw <- list(c(0.3, 0.7), c(0.2, 0.5, 0.3), c(0.6, 0.4))\nans <- numeric(0)",
            "library(purrr)\ngia <- list(c(10, 20), c(5, 15, 25), c(100, 200))\nw <- list(c(0.3, 0.7), c(0.2, 0.5, 0.3), c(0.6, 0.4))\nans <- map2_dbl(gia, w, weighted.mean)",
            hint="`map2_dbl(.x, .y, .f)` lặp song song qua từng cặp phần tử của `.x` và `.y`.",
        ),
        num_prob(
            "R249", "Lặp nhiều tham số song song bằng pmap_dbl()", TOPIC, "medium",
            "Cho bảng tham số đơn hàng:\n```r\ndon <- tibble(sl = c(10, 5, 8), gia = c(200, 350, 150), giam = c(0.1, 0.0, 0.2))\n```\nDùng `purrr::pmap_dbl(don, \\(sl, gia, giam) sl * gia * (1 - giam))` tính thành tiền cho từng dòng và gán vào `ans`.",
            "library(purrr)\nlibrary(tibble)\ndon <- tibble(sl = c(10, 5, 8), gia = c(200, 350, 150), giam = c(0.1, 0.0, 0.2))\nans <- numeric(0)",
            "library(purrr)\nlibrary(tibble)\ndon <- tibble(sl = c(10, 5, 8), gia = c(200, 350, 150), giam = c(0.1, 0.0, 0.2))\nans <- pmap_dbl(don, \\(sl, gia, giam) sl * gia * (1 - giam))",
            hint="Tên tham số trong hàm ẩn danh `\\(sl, gia, giam)` khớp tự động với tên cột của tibble `don`.",
        ),
        custom_prob(
            "R250", "Lặp kèm tên phần tử bằng imap_chr()", TOPIC, "easy",
            "Cho vector điểm trung bình `tb <- c(Toan = 8.2, Ly = 7.5, Hoa = 9.0)`. Dùng `purrr::imap_chr(tb, \\(v, nm) paste0(nm, ': ', v))` tạo vector chuỗi `c('Toan: 8.2', 'Ly: 7.5', 'Hoa: 9')` (bỏ tên bằng `unname()`). Gán vào `ans`.",
            "library(purrr)\ntb <- c(Toan = 8.2, Ly = 7.5, Hoa = 9.0)\nans <- character(0)",
            'library(purrr)\ntb <- c(Toan = 8.2, Ly = 7.5, Hoa = 9.0)\nans <- unname(imap_chr(tb, \\(v, nm) paste0(nm, ": ", v)))',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("Toan: 8.2", "Ly: 7.5", "Hoa: 9")
  act <- unname(get("ans", envir = user_env))
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "imap_chr() hoạt động chuẩn!")
}
""",
            hint="`imap_chr(x, \\(val, name) ...)` truyền cả giá trị lẫn tên của mỗi phần tử.",
        ),
        df_prob(
            "R251", "Đọc và gộp nhiều file bán hàng bằng map() + list_rbind()", TOPIC, "medium",
            "Trong `data/` có 4 file hợp lệ `ban_hang_01.csv` đến `ban_hang_04.csv` (lọc bằng `pattern = 'ban_hang_0[1-4]\\\\.csv$'`). Dùng `set_names(basename)` → `map(\\(f) read_csv(f, show_col_types = FALSE))` → `list_rbind(names_to = 'tep')` để gộp lại kèm cột tên tệp `tep`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nfiles <- sort(list.files("data", pattern = "ban_hang_0[1-4]\\\\.csv$", full.names = TRUE))\nans <- files |>\n  set_names(basename) |>\n  map(\\(f) read_csv(f, show_col_types = FALSE)) |>\n  list_rbind(names_to = "tep")',
            hint="Mẫu kinh điển Bài 7: `files |> set_names(basename) |> map(read_csv) |> list_rbind(names_to = 'tep')`.",
            dataset=DS_SALES,
        ),
        df_prob(
            "R252", "Lọc phần tử trong List bằng purrr::keep() và discard()", TOPIC, "easy",
            "Từ `mpg`, dùng `purrr::keep(mpg, is.numeric)` giữ lại chỉ các cột số, sau đó biến thành bảng 1 dòng chứa tổng (`sum`) của từng cột số (`map_dbl(..., sum) |> as_tibble_row()`). Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            "library(tidyverse)\nans <- mpg |> keep(is.numeric) |> map_dbl(sum) |> as_tibble_row()",
            hint="Dùng `keep(is.numeric)` rồi `map_dbl(sum) |> as_tibble_row()`.",
        ),
        num_prob(
            "R253", "Tích lũy liên tiếp bằng purrr::reduce()", TOPIC, "medium",
            "Cho danh sách 4 tập số nguyên:\n```r\ntap <- list(c(1, 2, 3, 4, 5), c(2, 4, 5, 6), c(2, 5, 7, 8), c(2, 5, 9))\n```\nDùng `purrr::reduce(tap, intersect)` tìm các phần tử chung có mặt ở **cả 4 tập**, rồi tính tổng của chúng gán vào `ans`.",
            "library(purrr)\ntap <- list(c(1, 2, 3, 4, 5), c(2, 4, 5, 6), c(2, 5, 7, 8), c(2, 5, 9))\nans <- 0",
            "library(purrr)\ntap <- list(c(1, 2, 3, 4, 5), c(2, 4, 5, 6), c(2, 5, 7, 8), c(2, 5, 9))\nans <- sum(reduce(tap, intersect))",
            hint="`reduce(list, intersect)` lấy giao lần lượt qua toàn bộ danh sách.",
        ),
        df_prob(
            "R254", "Nối liên tiếp nhiều bảng bằng purrr::reduce(..., left_join)", TOPIC, "hard",
            "Cho danh sách 3 bảng cùng khóa `id`:\n```r\nd1 <- tibble(id = 1:3, a = c(10, 20, 30))\nd2 <- tibble(id = 1:3, b = c(1, 2, 3))\nd3 <- tibble(id = 1:3, c = c(5, 5, 5))\n```\nDùng `purrr::reduce(list(d1, d2, d3), \\(x, y) left_join(x, y, by = join_by(id)))` nối cả 3 bảng thành 1 bảng. Gán vào `ans`.",
            "library(tidyverse)\nd1 <- tibble(id = 1:3, a = c(10, 20, 30))\nd2 <- tibble(id = 1:3, b = c(1, 2, 3))\nd3 <- tibble(id = 1:3, c = c(5, 5, 5))\nans <- NULL",
            "library(tidyverse)\nd1 <- tibble(id = 1:3, a = c(10, 20, 30))\nd2 <- tibble(id = 1:3, b = c(1, 2, 3))\nd3 <- tibble(id = 1:3, c = c(5, 5, 5))\nans <- reduce(list(d1, d2, d3), \\(x, y) left_join(x, y, by = join_by(id)))",
            hint="`reduce(list_of_dfs, left_join)` là mẫu rất gọn khi cần join nhiều bảng có cùng khóa.",
        ),
        df_prob(
            "R255", "List-column: nest() + map(lm) ước lượng hồi quy theo từng nhóm", TOPIC, "hard",
            "*(Kỹ thuật đỉnh cao Bài 7)* Trên `mtcars`, dùng `nest(.by = cyl)` gom dữ liệu từng nhóm xi-lanh, sau đó trong `mutate()`:\n- Khớp mô hình `model = map(data, \\(d) lm(mpg ~ wt, data = d))`\n- Trích hệ số xác định `r2 = map_dbl(model, \\(m) summary(m)$r.squared)`\n- Trích hệ số góc `slope = map_dbl(model, \\(m) coef(m)[['wt']])`\n\nGiữ 3 cột `cyl`, `r2`, `slope` (làm tròn 4 chữ số thập phân) và sắp tăng dần theo `cyl`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- mtcars |>\n  nest(.by = cyl) |>\n  mutate(\n    model = map(data, \\(d) lm(mpg ~ wt, data = d)),\n    r2 = round(map_dbl(model, \\(m) summary(m)$r.squared), 4),\n    slope = round(map_dbl(model, \\(m) coef(m)[["wt"]]), 4)\n  ) |>\n  select(cyl, r2, slope) |>\n  arrange(cyl)',
            hint="Kết hợp `nest(.by = cyl)` + `map(data, \\(d) lm(...))` + `map_dbl(model, ...)`.",
        ),
        df_prob(
            "R256", "List-column: Khớp mô hình giá kim cương theo từng mức cut", TOPIC, "hard",
            "Trên `diamonds`, gom nhóm bằng `nest(.by = cut)`, khớp `lm(price ~ carat, data = d)` cho từng mức `cut`, trích hệ số góc `gia_moi_carat = round(map_dbl(model, \\(m) coef(m)[['carat']]), 1)` và `r2 = round(map_dbl(model, \\(m) summary(m)$r.squared), 4)`. Giữ 3 cột `cut`, `gia_moi_carat`, `r2` và sắp theo `cut`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- diamonds |>\n  nest(.by = cut) |>\n  mutate(\n    model = map(data, \\(d) lm(price ~ carat, data = d)),\n    gia_moi_carat = round(map_dbl(model, \\(m) coef(m)[["carat"]]), 1),\n    r2 = round(map_dbl(model, \\(m) summary(m)$r.squared), 4)\n  ) |>\n  select(cut, gia_moi_carat, r2) |>\n  arrange(cut)',
            hint="Tương tự mẫu `nest(.by = cut)` + `map(data, ...)` + `map_dbl()`.",
        ),
        # --- Part 3: Error Handling — tryCatch, safely, possibly, quietly (R257 - R265) ---
        custom_prob(
            "R257", "Bắt lỗi an toàn bằng tryCatch()", TOPIC, "easy",
            "Viết hàm `chia_an_toan(a, b)` trả về `a / b`, nhưng nếu `b == 0` thì gọi `stop('Khong chia duoc cho 0')`, và viết hàm `goi_an_toan(a, b)` bọc `chia_an_toan(a, b)` bằng `tryCatch(..., error = function(e) NA_real_)` để khi lỗi trả về `NA_real_` thay vì dừng chương trình.",
            "chia_an_toan <- function(a, b) {\n  if (b == 0) stop('Khong chia duoc cho 0')\n  a / b\n}\ngoi_an_toan <- function(a, b) {\n  # Dùng tryCatch\n}\n",
            'chia_an_toan <- function(a, b) {\n  if (b == 0) stop("Khong chia duoc cho 0")\n  a / b\n}\ngoi_an_toan <- function(a, b) {\n  tryCatch(chia_an_toan(a, b), error = function(e) NA_real_)\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("goi_an_toan", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `goi_an_toan`."))
  f <- get("goi_an_toan", envir = user_env)
  if (abs(f(10, 2) - 5) > 1e-6) return(list(passed = FALSE, message = "Sai với (10, 2)."))
  if (!is.na(f(10, 0))) return(list(passed = FALSE, message = "Khi chia cho 0 phải trả về NA."))
  list(passed = TRUE, message = "tryCatch() xử lý lỗi mượt mà!")
}
""",
            hint="Dùng `tryCatch(expr, error = function(e) NA_real_)`.",
        ),
        num_prob(
            "R258", "Xử lý lỗi hàng loạt với purrr::possibly()", TOPIC, "medium",
            "Cho danh sách đầu vào hỗn hợp `ds <- list(10, 'abc', 25, NULL, 15)`. Dùng `possibly(\\(x) log(x), otherwise = NA_real_)` kết hợp `map_dbl()` tính log tự nhiên cho từng phần tử (lỗi trả về `NA_real_`), rồi tính tổng các kết quả hợp lệ `sum(..., na.rm = TRUE)` gán vào `ans`.",
            "library(purrr)\nds <- list(10, 'abc', 25, NULL, 15)\nans <- 0",
            'library(purrr)\nds <- list(10, "abc", 25, NULL, 15)\nsafe_log <- possibly(\\(x) log(x), otherwise = NA_real_)\nans <- sum(map_dbl(ds, safe_log), na.rm = TRUE)',
            hint="`possibly(.f, otherwise = NA_real_)` bọc hàm để không làm gãy cả vòng lặp `map_dbl()`.",
        ),
        df_prob(
            "R259", "Đọc hàng loạt file bán hàng có 1 file lỗi bằng possibly() + list_rbind()", TOPIC, "hard",
            "*(Tình huống thực tế Bài 7)* Thư mục `data/` có 5 file `ban_hang_*.csv`, trong đó `ban_hang_05_loi.csv` **bị thiếu cột `don_gia`**. Viết hàm kiểm tra đủ 5 cột (`ngay`, `chi_nhanh`, `san_pham`, `so_luong`, `don_gia`, thiếu thì `stop()`), bọc hàm đó bằng `possibly(..., otherwise = NULL)`, chạy qua toàn bộ 5 file rồi gộp các file hợp lệ bằng `list_rbind()` (tự động bỏ qua `NULL`!). Tính tổng doanh thu `tong_dt = sum(so_luong * don_gia)` theo `chi_nhanh`, sắp theo `chi_nhanh`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\ndoc_chuan <- function(path) {\n  df <- read_csv(path, show_col_types = FALSE)\n  req <- c("ngay", "chi_nhanh", "san_pham", "so_luong", "don_gia")\n  if (length(setdiff(req, names(df))) > 0) stop("Thieu cot")\n  df\n}\ndoc_an_toan <- possibly(doc_chuan, otherwise = NULL)\nfiles <- sort(list.files("data", pattern = "^ban_hang_.*\\\\.csv$", full.names = TRUE))\nans <- files |>\n  map(doc_an_toan) |>\n  list_rbind() |>\n  summarise(tong_dt = sum(so_luong * don_gia), .by = chi_nhanh) |>\n  arrange(chi_nhanh)',
            hint="Khi `possibly(..., otherwise = NULL)` trả về `NULL` cho file hỏng, `list_rbind()` sẽ tự động bỏ qua nó!",
            dataset=DS_SALES,
        ),
        df_prob(
            "R260", "Ghi nhận báo cáo file thành công và file lỗi bằng purrr::safely()", TOPIC, "hard",
            "Đọc tất cả 5 file `ban_hang_*.csv` trong `data/` qua hàm kiểm tra đủ 5 cột bọc bởi `purrr::safely()`. Tạo bảng báo cáo gồm 2 cột `tep` (tên file qua `basename`) và `thanh_cong` (`TRUE` nếu `is.null(res$error)`, ngược lại `FALSE`), sắp tăng dần theo `tep`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\ndoc_chuan <- function(path) {\n  df <- read_csv(path, show_col_types = FALSE)\n  req <- c("ngay", "chi_nhanh", "san_pham", "so_luong", "don_gia")\n  if (length(setdiff(req, names(df))) > 0) stop("Thieu cot")\n  df\n}\nfiles <- sort(list.files("data", pattern = "^ban_hang_.*\\\\.csv$", full.names = TRUE))\nres_list <- map(files, safely(doc_chuan))\nans <- tibble(tep = basename(files), thanh_cong = map_lgl(res_list, \\(r) is.null(r$error)))',
            hint="`safely()` luôn trả về `list(result = ..., error = ...)`; kiểm tra thành công bằng `is.null(r$error)`.",
            dataset=DS_SALES,
        ),
        num_prob(
            "R261", "Ghi nhận cảnh báo (warning) mà không in ra bằng quietly()", TOPIC, "medium",
            "Cho danh sách đầu vào `vals <- list(4, -1, 9, -4, 16)`. Bọc hàm `sqrt` bằng `purrr::quietly(sqrt)` và áp dụng lên `vals`. Đếm xem có bao nhiêu phần tử phát sinh cảnh báo (`length(x$warnings) > 0`). Gán số lượng vào `ans`.",
            "library(purrr)\nvals <- list(4, -1, 9, -4, 16)\nans <- 0",
            "library(purrr)\nvals <- list(4, -1, 9, -4, 16)\nq_sqrt <- quietly(sqrt)\nres <- map(vals, q_sqrt)\nans <- sum(map_lgl(res, \\(r) length(r$warnings) > 0))",
            hint="`quietly(sqrt)(-1)` không in warning mà lưu chuỗi cảnh báo vào `$warnings`.",
        ),
        num_prob(
            "R262", "Dùng map_dbl() trích xuất phần tử theo tên hoặc vị trí (Plucking)", TOPIC, "easy",
            "Cho danh sách kết quả API:\n```r\nitems <- list(list(id = 1, score = 8.5), list(id = 2, score = 9.2), list(id = 3, score = 7.8))\n```\nDùng cú pháp rút gọn `map_dbl(items, 'score')` của `purrr` để trích nhanh vector điểm và gán vào `ans`.",
            "library(purrr)\nitems <- list(list(id = 1, score = 8.5), list(id = 2, score = 9.2), list(id = 3, score = 7.8))\nans <- numeric(0)",
            'library(purrr)\nitems <- list(list(id = 1, score = 8.5), list(id = 2, score = 9.2), list(id = 3, score = 7.8))\nans <- map_dbl(items, "score")',
            hint="Truyền tên chuỗi `'score'` trực tiếp vào `map_dbl(items, 'score')` tương đương `pluck('score')`.",
        ),
        num_prob(
            "R263", "Tính tổng tích lũy theo công thức tùy chỉnh bằng accumulate()", TOPIC, "medium",
            "Cho lãi suất từng năm trong 4 năm `r <- c(0.05, 0.08, 0.06, 0.10)` và vốn ban đầu `.init = 100`. Dùng `purrr::accumulate(r, \\(von, ls) von * (1 + ls), .init = 100)` để tính dãy số dư từ năm 0 đến năm 4 (vector độ dài 5). Gán vào `ans`.",
            "library(purrr)\nr <- c(0.05, 0.08, 0.06, 0.10)\nans <- numeric(0)",
            "library(purrr)\nr <- c(0.05, 0.08, 0.06, 0.10)\nans <- accumulate(r, \\(von, ls) von * (1 + ls), .init = 100)",
            hint="`accumulate()` giống `reduce()` nhưng giữ lại toàn bộ các giá trị trung gian.",
        ),
        custom_prob(
            "R264", "Dùng purrr::walk2() ghi từng nhóm ra nhiều file CSV riêng", TOPIC, "medium",
            "Từ `iris`, tách dữ liệu theo từng loài (`split(iris, iris$Species)`) và dùng `purrr::iwalk()` (hoặc `walk2()`) ghi ra 3 file `setosa.csv`, `versicolor.csv`, `virginica.csv` ngay trong thư mục làm việc hiện tại.",
            "library(tidyverse)\n# Tách iris theo Species và ghi 3 file CSV\n",
            'library(tidyverse)\niris |>\n  split(iris$Species) |>\n  iwalk(\\(df, sp) write_csv(df, paste0(sp, ".csv")))',
            """
check <- function(user_env, stdout, hidden_dir) {
  files <- c("setosa.csv", "versicolor.csv", "virginica.csv")
  for (f in files) {
    if (!file.exists(f)) return(list(passed = FALSE, message = paste("Thiếu file:", f)))
    d <- readr::read_csv(f, show_col_types = FALSE)
    if (nrow(d) != 50) return(list(passed = FALSE, message = paste("File", f, "phải có 50 dòng.")))
  }
  list(passed = TRUE, message = "Đã tách và ghi đủ 3 file CSV bằng walk/iwalk!")
}
""",
            hint="`walk()` / `iwalk()` dùng cho tác dụng phụ như ghi file (`write_csv`).",
        ),
        custom_prob(
            "R265", "Hàm tổng hợp pipeline sạch dữ liệu tái sử dụng (Reusable Function)", TOPIC, "hard",
            "Viết hàm `chuan_hoa_bang_diem(df)` nhận vào bảng có các cột số điểm (như `diem_r`, `diem_sql`), tự động áp dụng `across(where(is.numeric), \\(x) round(if_else(is.na(x), median(x, na.rm = TRUE), x), 2))` để điền khuyết bằng trung vị và làm tròn 2 chữ số cho mọi cột số, giữ nguyên các cột không phải số.",
            "library(dplyr)\nchuan_hoa_bang_diem <- function(df) {\n  # Code của bạn\n}\n",
            "library(dplyr)\nchuan_hoa_bang_diem <- function(df) {\n  df |> mutate(across(where(is.numeric), \\(x) round(if_else(is.na(x), median(x, na.rm = TRUE), x), 2)))\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("chuan_hoa_bang_diem", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `chuan_hoa_bang_diem`."))
  f <- get("chuan_hoa_bang_diem", envir = user_env)
  d <- tibble::tibble(ten = c("A", "B", "C", "D"), x = c(6.123, NA, 8.456, 10.0), y = c(5, 7, NA, 9))
  out <- f(d)
  if (any(is.na(out$x)) || any(is.na(out$y))) return(list(passed = FALSE, message = "Vẫn còn giá trị NA ở cột số."))
  if (abs(out$x[2] - 8.46) > 1e-4 || abs(out$y[3] - 7) > 1e-4) return(list(passed = FALSE, message = "Sai giá trị trung vị điền khuyết hoặc làm tròn."))
  if (!identical(out$ten, d$ten)) return(list(passed = FALSE, message = "Cột chuỗi `ten` bị thay đổi."))
  list(passed = TRUE, message = "Hàm chuan_hoa_bang_diem() chính xác!")
}
""",
            hint="Kết hợp `mutate(across(where(is.numeric), ...))` bên trong thân hàm.",
        ),
    ]

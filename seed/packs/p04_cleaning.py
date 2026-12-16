"""Topic 04: Làm Sạch Dữ Liệu — stringr, lubridate, forcats, NA (45 problems: R116 - R160)."""
from seed.packs import custom_prob, df_prob, num_prob

TOPIC = "04. Làm Sạch Dữ Liệu"
DS = "vn_commerce"


def build_problems() -> list[dict]:
    return [
        # --- Part 1: stringr & Regex (R116 - R130) ---
        custom_prob(
            "R116", "Chuẩn hóa họ tên với str_squish() và str_to_title()", TOPIC, "easy",
            "Cho `ten <- c('  nguyen   van an ', 'TRAN  THI BINH', '  le minh   chi')`. Dùng `stringr` làm sạch khoảng trắng thừa hai đầu & ở giữa rồi viết hoa chữ cái đầu mỗi từ. Gán vector chuỗi vào `ans`.",
            "library(stringr)\nten <- c('  nguyen   van an ', 'TRAN  THI BINH', '  le minh   chi')\nans <- character(0)",
            "library(stringr)\nten <- c('  nguyen   van an ', 'TRAN  THI BINH', '  le minh   chi')\nans <- ten |> str_squish() |> str_to_title()",
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("Nguyen Van An", "Tran Thi Binh", "Le Minh Chi")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=" | "))))
  list(passed = TRUE, message = "Chuẩn hóa họ tên chính xác!")
}
""",
            hint="Kết hợp `str_squish()` (gộp cả khoảng trắng ở giữa) với `str_to_title()`.",
        ),
        custom_prob(
            "R117", "Chuẩn hóa số điện thoại bằng str_remove_all()", TOPIC, "easy",
            "Cho `sdt <- c('0901-234-567', '(091) 234 5678', '0987.654.321')`. Xóa mọi ký tự **không phải chữ số** (`[^0-9]` hoặc `\\D`) để còn lại chuỗi 10 chữ số thuần. Gán vào `ans`.",
            "library(stringr)\nsdt <- c('0901-234-567', '(091) 234 5678', '0987.654.321')\nans <- character(0)",
            'library(stringr)\nsdt <- c("0901-234-567", "(091) 234 5678", "0987.654.321")\nans <- str_remove_all(sdt, "\\\\D")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("0901234567", "0912345678", "0987654321")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Làm sạch SĐT chính xác!")
}
""",
            hint="Dùng `str_remove_all(sdt, '\\\\D')` hoặc `str_replace_all(sdt, '[^0-9]', '')`.",
        ),
        custom_prob(
            "R118", "Đệm số 0 tạo mã chuẩn bằng str_pad()", TOPIC, "easy",
            "Cho số thứ tự `stt <- c(1, 15, 203, 9)`. Tạo mã đơn hàng dạng `'DH-0001'`, `'DH-0015'`, `'DH-0203'`, `'DH-0009'` (đủ 4 chữ số sau `'DH-'`). Gán vào `ans`.",
            "library(stringr)\nstt <- c(1, 15, 203, 9)\nans <- character(0)",
            'library(stringr)\nstt <- c(1, 15, 203, 9)\nans <- str_c("DH-", str_pad(stt, width = 4, side = "left", pad = "0"))',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("DH-0001", "DH-0015", "DH-0203", "DH-0009")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Tạo mã chuẩn chính xác!")
}
""",
            hint="Dùng `str_pad(stt, width = 4, pad = '0')` kết hợp `str_c('DH-', ...)`.",
        ),
        custom_prob(
            "R119", "Tách họ và tên gọi bằng str_split_i()", TOPIC, "easy",
            "Cho `ho_ten <- c('Nguyen Van An', 'Tran Thi Binh', 'Le Minh Chi')`. Dùng `str_split_i()` lấy **tên gọi** (từ cuối cùng: `'An'`, `'Binh'`, `'Chi'`). Gán vào `ans`.",
            "library(stringr)\nho_ten <- c('Nguyen Van An', 'Tran Thi Binh', 'Le Minh Chi')\nans <- character(0)",
            'library(stringr)\nho_ten <- c("Nguyen Van An", "Tran Thi Binh", "Le Minh Chi")\nans <- str_split_i(ho_ten, " ", -1)',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("An", "Binh", "Chi")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Tách tên gọi thành công!")
}
""",
            hint="Chỉ số âm `-1` trong `str_split_i(x, ' ', -1)` lấy phần tử cuối cùng.",
        ),
        num_prob(
            "R120", "Đếm số email thuộc tên miền trường học (.edu.vn)", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Dùng `str_ends()` (hoặc `str_detect()`) đếm số đơn hàng có `email` kết thúc bằng `'.edu.vn'`. Gán số lượng vào `ans`.",
            "library(tidyverse)\nans <- 0",
            'library(tidyverse)\ndf <- read_csv("data/don_hang.csv", show_col_types = FALSE)\nans <- sum(str_ends(df$email, fixed(".edu.vn")))',
            hint="Chú ý dấu `.` trong regex khớp mọi ký tự — hãy dùng `fixed('.edu.vn')` hoặc `'\\\\.edu\\\\.vn$'`.",
            dataset=DS,
        ),
        df_prob(
            "R121", "Trích xuất tên miền (domain) từ địa chỉ email", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Tạo cột `domain` chứa phần sau ký tự `@` của `email` (vd `'ueh.edu.vn'`, `'gmail.com'`), rồi đếm số đơn hàng theo từng `domain` bằng `count(domain, sort = TRUE)`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(domain = str_split_i(email, "@", 2)) |>\n  count(domain, sort = TRUE)',
            hint="Dùng `str_split_i(email, '@', 2)` hoặc `str_extract(email, '(?<=@).+')`.",
            dataset=DS,
        ),
        num_prob(
            "R122", "Trích xuất số từ chuỗi mô tả bằng Regex", TOPIC, "easy",
            "Cho vector chuỗi `gia_text <- c('Gia: 120k VND', 'KM con 85k', 'Gia goc 250k')`. Dùng `str_extract(gia_text, '\\\\d+')` và `as.numeric()` trích các con số, rồi tính tổng của chúng gán vào `ans`.",
            "library(stringr)\ngia_text <- c('Gia: 120k VND', 'KM con 85k', 'Gia goc 250k')\nans <- 0",
            'library(stringr)\ngia_text <- c("Gia: 120k VND", "KM con 85k", "Gia goc 250k")\nans <- sum(as.numeric(str_extract(gia_text, "\\\\d+")))',
            hint="`\\\\d+` khớp chuỗi chữ số liên tiếp đầu tiên.",
        ),
        num_prob(
            "R123", "Đếm số nguyên âm trong bộ câu stringr::sentences", TOPIC, "medium",
            "Xét 50 câu đầu tiên của `stringr::sentences` (`sentences[1:50]`). Đếm tổng số chữ cái nguyên âm (`a, e, i, o, u`, không phân biệt hoa thường) xuất hiện trong 50 câu đó. Gán vào `ans`.",
            "library(stringr)\nans <- 0",
            'library(stringr)\nans <- sum(str_count(sentences[1:50], regex("[aeiou]", ignore_case = TRUE)))',
            hint="Dùng `str_count(..., regex('[aeiou]', ignore_case = TRUE))`.",
        ),
        custom_prob(
            "R124", "Chuyển đổi định dạng ngày chuỗi bằng Regex Backreference", TOPIC, "medium",
            "Cho vector chuỗi ngày `ngay <- c('05/01/2026', '28/02/2026', '15/11/2025')`. Dùng `str_replace()` với nhóm ngoặc `()` và tham chiếu ngược `\\3-\\2-\\1` đổi thành chuẩn ISO `'2026-01-05'`, `'2026-02-28'`, `'2025-11-15'`. Gán vào `ans`.",
            "library(stringr)\nngay <- c('05/01/2026', '28/02/2026', '15/11/2025')\nans <- character(0)",
            'library(stringr)\nngay <- c("05/01/2026", "28/02/2026", "15/11/2025")\nans <- str_replace(ngay, "^(\\\\d{2})/(\\\\d{2})/(\\\\d{4})$", "\\\\3-\\\\2-\\\\1")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("2026-01-05", "2026-02-28", "2025-11-15")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Đổi định dạng ngày bằng backreference chính xác!")
}
""",
            hint="Mẫu `^(\\\\d{2})/(\\\\d{2})/(\\\\d{4})$` bắt 3 nhóm `(ngày)/(tháng)/(năm)` và thay bằng `\\\\3-\\\\2-\\\\1`.",
        ),
        custom_prob(
            "R125", "Trích xuất mã sản phẩm theo mẫu cố định bằng Regex", TOPIC, "medium",
            "Cho `ghi_chu <- c('Mua ma SP-102 gap', 'Khong co ma', 'Don SP-045 va SP-999')`. Dùng `str_extract()` trích mã dạng `SP-` theo sau bởi đúng 3 chữ số (phần tử không khớp trả về `NA`). Gán vào `ans`.",
            "library(stringr)\nghi_chu <- c('Mua ma SP-102 gap', 'Khong co ma', 'Don SP-045 va SP-999')\nans <- character(0)",
            'library(stringr)\nghi_chu <- c("Mua ma SP-102 gap", "Khong co ma", "Don SP-045 va SP-999")\nans <- str_extract(ghi_chu, "SP-\\\\d{3}")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("SP-102", NA, "SP-045")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Trích xuất mã sản phẩm chính xác!")
}
""",
            hint="Dùng `str_extract(ghi_chu, 'SP-\\\\d{3}')`.",
        ),
        custom_prob(
            "R126", "Phát hiện từ bị gõ lặp liền kề bằng Backreference", TOPIC, "hard",
            "Cho `cau <- c('toi hoc hoc R rat vui', 'du lieu sach dep', 'day la la bai tap', 'hello world')`. Dùng regex với tham chiếu ngược `\\b(\\w+)\\s+\\1\\b` lọc giữ lại những câu có từ lặp liên tiếp (`str_subset`). Gán vào `ans`.",
            "library(stringr)\ncau <- c('toi hoc hoc R rat vui', 'du lieu sach dep', 'day la la bai tap', 'hello world')\nans <- character(0)",
            'library(stringr)\ncau <- c("toi hoc hoc R rat vui", "du lieu sach dep", "day la la bai tap", "hello world")\nans <- str_subset(cau, "\\\\b(\\\\w+)\\\\s+\\\\1\\\\b")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("toi hoc hoc R rat vui", "day la la bai tap")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=" | "))))
  list(passed = TRUE, message = "Phát hiện từ lặp bằng backreference chính xác!")
}
""",
            hint="Nhóm `(\\\\w+)` bắt một từ, sau đó `\\\\s+\\\\1\\\\b` khớp chính từ đó lặp lại ngay sau khoảng trắng.",
        ),
        custom_prob(
            "R127", "Tạo chuỗi báo cáo động với str_glue()", TOPIC, "easy",
            "Cho `ten <- c('An', 'Binh')` và `diem <- c(8.5, 9.0)`. Dùng `str_glue()` tạo vector chuỗi `ans` gồm `'SV An dat 8.5 diem'` và `'SV Binh dat 9 diem'`.",
            "library(stringr)\nten <- c('An', 'Binh')\ndiem <- c(8.5, 9.0)\nans <- character(0)",
            'library(stringr)\nten <- c("An", "Binh")\ndiem <- c(8.5, 9.0)\nans <- as.character(str_glue("SV {ten} dat {diem} diem"))',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("SV An dat 8.5 diem", "SV Binh dat 9 diem")
  act <- as.character(get("ans", envir = user_env))
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=" | "))))
  list(passed = TRUE, message = "str_glue() hoạt động chuẩn!")
}
""",
            hint="Đặt biểu thức R trong `{ }` bên trong `str_glue(\"SV {ten} dat {diem} diem\")`.",
        ),
        custom_prob(
            "R128", "So sánh str_c() và paste() khi có NA", TOPIC, "easy",
            "Cho `ho <- c('Nguyen', 'Tran', NA)` và `ten <- c('An', NA, 'Chi')`. Dùng `str_c(ho, ten, sep = ' ')` (giữ `NA` lan truyền đúng chuẩn) và gán vào `ans`.",
            "library(stringr)\nho <- c('Nguyen', 'Tran', NA)\nten <- c('An', NA, 'Chi')\nans <- character(0)",
            'library(stringr)\nho <- c("Nguyen", "Tran", NA)\nten <- c("An", NA, "Chi")\nans <- str_c(ho, ten, sep = " ")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("Nguyen An", NA, NA)
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = "Cần dùng str_c() để phần tử chứa NA cho ra NA thật (không phải chuỗi 'NA')."))
  list(passed = TRUE, message = "Chính xác! str_c() xử lý NA an toàn hơn paste().")
}
""",
            hint="`paste()` biến `NA` thành chữ `'NA'`, còn `str_c()` giữ nguyên giá trị `NA`.",
        ),
        custom_prob(
            "R129", "Kiểm tra số điện thoại hợp lệ tại Việt Nam bằng Regex", TOPIC, "medium",
            "Cho `ds_sdt <- c('0901234567', '0381234567', '1901234567', '09012345', '091234567a')`. Lọc giữ lại các SĐT hợp lệ: bắt đầu bằng `0`, theo sau là 1 chữ số thuộc `[3,5,7,8,9]`, và thêm đúng 8 chữ số nữa (tổng 10 chữ số). Gán vào `ans`.",
            "library(stringr)\nds_sdt <- c('0901234567', '0381234567', '1901234567', '09012345', '091234567a')\nans <- character(0)",
            'library(stringr)\nds_sdt <- c("0901234567", "0381234567", "1901234567", "09012345", "091234567a")\nans <- str_subset(ds_sdt, "^0[35789]\\\\d{8}$")',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("0901234567", "0381234567")
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Regex SĐT Việt Nam chính xác!")
}
""",
            hint="Nhớ neo cả đầu `^` và cuối `$`: `^0[35789]\\\\d{8}$`.",
        ),
        df_prob(
            "R130", "Làm sạch đồng thời tên khách hàng, SĐT và kênh trong don_hang.csv", TOPIC, "medium",
            "Đọc `data/don_hang.csv`. Tạo bảng sạch gồm 4 cột `ma_don`, `khach_hang` (chuẩn hóa `str_squish |> str_to_title`), `sdt` (chỉ giữ chữ số), và `kenh` (viết thường `str_to_lower`). Giữ nguyên thứ tự dòng, gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(\n    khach_hang = khach_hang |> str_squish() |> str_to_title(),\n    sdt = str_remove_all(sdt, "\\\\D"),\n    kenh = str_to_lower(kenh)\n  ) |>\n  select(ma_don, khach_hang, sdt, kenh)',
            hint="Áp dụng chuỗi làm sạch trong `mutate()` rồi `select()` 4 cột yêu cầu.",
            dataset=DS,
        ),
        # --- Part 2: lubridate (R131 - R142) ---
        df_prob(
            "R131", "Chuyển chuỗi ngày kiểu Việt Nam (dd/mm/yyyy) với dmy()", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Chuyển cột `ngay_dat` (dạng `'05/01/2026'`) sang kiểu `Date` bằng `lubridate::dmy()`, rồi thêm cột `thang = month(ngay_dat)`. Giữ 3 cột `ma_don`, `ngay_dat`, `thang` và gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(ngay_dat = dmy(ngay_dat), thang = month(ngay_dat)) |>\n  select(ma_don, ngay_dat, thang)',
            hint="Không dùng `as.Date()` trực tiếp cho `dd/mm/yyyy`! Hãy dùng `lubridate::dmy()`.",
            dataset=DS,
        ),
        num_prob(
            "R132", "Đọc cột ngày trộn nhiều định dạng bằng parse_date_time()", TOPIC, "medium",
            "Cho vector ngày trộn lẫn: `s <- c('15/03/2026', '2026-04-20', '01-05-2026', '31/02/2026')`. Dùng `parse_date_time(s, orders = c('dmy', 'ymd'))` chuyển đổi, rồi đếm số ngày đọc thành công (không `NA`). Gán vào `ans`.",
            "library(lubridate)\ns <- c('15/03/2026', '2026-04-20', '01-05-2026', '31/02/2026')\nans <- 0",
            'library(lubridate)\ns <- c("15/03/2026", "2026-04-20", "01-05-2026", "31/02/2026")\nd <- suppressWarnings(parse_date_time(s, orders = c("dmy", "ymd")))\nans <- sum(!is.na(d))',
            hint="Ngày `'31/02/2026'` không tồn tại nên `parse_date_time()` tự trả về `NA`.",
        ),
        df_prob(
            "R133", "Ghép ngày từ các cột số rời bằng make_date()", TOPIC, "easy",
            "Từ `airquality` (10 dòng đầu), dùng `lubridate::make_date(year = 1973, month = Month, day = Day)` tạo cột `ngay`. Giữ 3 cột `ngay`, `Ozone`, `Temp` và gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            "library(tidyverse)\nans <- airquality |> slice_head(n = 10) |> mutate(ngay = make_date(1973, Month, Day)) |> select(ngay, Ozone, Temp)",
            hint="Dùng `make_date(1973, Month, Day)`.",
        ),
        df_prob(
            "R134", "Gom nhóm doanh thu theo tháng chuẩn với floor_date()", TOPIC, "medium",
            "Đọc `data/don_hang.csv`. Chuyển `ngay_dat = dmy(ngay_dat)`, tạo cột `thang_ky = floor_date(ngay_dat, 'month')`, rồi tính `so_don = n()` và `tong_dt = sum(doanh_thu, na.rm = TRUE)` theo `thang_ky`. Sắp xếp tăng dần theo `thang_ky`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(thang_ky = floor_date(dmy(ngay_dat), "month")) |>\n  summarise(so_don = n(), tong_dt = sum(doanh_thu, na.rm = TRUE), .by = thang_ky) |>\n  arrange(thang_ky)',
            hint="`floor_date(ngay, 'month')` giữ cả thông tin năm + tháng ở dạng `Date` nên không gộp nhầm tháng giữa các năm.",
            dataset=DS,
        ),
        num_prob(
            "R135", "Đếm số đơn hàng phát sinh vào cuối tuần (wday)", TOPIC, "medium",
            "Đọc `data/don_hang.csv`. Dùng `wday(dmy(ngay_dat), week_start = 1)` (Thứ Hai = 1, ..., Thứ Bảy = 6, Chủ Nhật = 7) đếm xem có bao nhiêu đơn hàng đặt vào Thứ Bảy hoặc Chủ Nhật (`>= 6`). Gán vào `ans`.",
            "library(tidyverse)\nans <- 0",
            'library(tidyverse)\ndf <- read_csv("data/don_hang.csv", show_col_types = FALSE)\nans <- sum(wday(dmy(df$ngay_dat), week_start = 1) >= 6)',
            hint="Mặc định `wday()` tính Chủ Nhật = 1; đặt `week_start = 1` để Thứ Hai = 1 và cuối tuần là `6, 7`.",
            dataset=DS,
        ),
        num_prob(
            "R136", "Tính khoảng cách số ngày giữa hai mốc thời gian", TOPIC, "easy",
            "Cho ngày đặt hàng `dat <- dmy(c('01/01/2026', '15/02/2026', '20/03/2026'))` và ngày giao hàng `giao <- dmy(c('05/01/2026', '22/02/2026', '23/03/2026'))`. Tính số ngày giao hàng trung bình (`as.numeric(giao - dat)`) gán vào `ans`.",
            "library(lubridate)\ndat <- dmy(c('01/01/2026', '15/02/2026', '20/03/2026'))\ngiao <- dmy(c('05/01/2026', '22/02/2026', '23/03/2026'))\nans <- 0",
            'library(lubridate)\ndat <- dmy(c("01/01/2026", "15/02/2026", "20/03/2026"))\ngiao <- dmy(c("05/01/2026", "22/02/2026", "23/03/2026"))\nans <- mean(as.numeric(giao - dat))',
            hint="Chuyển `difftime` sang số bằng `as.numeric()` trước khi tính tiếp.",
        ),
        custom_prob(
            "R137", "Cộng tháng an toàn ngày cuối tháng bằng toán tử %m+%", TOPIC, "medium",
            "Cho ngày chốt kỳ `d <- ymd(c('2026-01-31', '2026-03-31', '2024-01-31'))`. Hãy cộng thêm đúng 1 tháng bằng toán tử `%m+% months(1)` để không bị `NA` ở ngày 31. Gán vector `Date` kết quả vào `ans`.",
            "library(lubridate)\nd <- ymd(c('2026-01-31', '2026-03-31', '2024-01-31'))\nans <- as.Date(character(0))",
            'library(lubridate)\nd <- ymd(c("2026-01-31", "2026-03-31", "2024-01-31"))\nans <- d %m+% months(1)',
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- lubridate::ymd(c("2026-02-28", "2026-04-30", "2024-02-29"))
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Toán tử %m+% xử lý ngày cuối tháng và năm nhuận chính xác!")
}
""",
            hint="`ymd('2026-01-31') + months(1)` trả về `NA`; dùng `%m+%` sẽ tự kẹp về `2026-02-28` (và `2024-02-29` ở năm nhuận).",
        ),
        num_prob(
            "R138", "Tính tuổi chính xác bằng Interval (%--%) và time_length()", TOPIC, "medium",
            "Cho ngày sinh `ns <- ymd(c('2000-05-10', '2004-12-20', '1998-01-01'))` và ngày mốc `moc <- ymd('2026-06-01')`. Tính tuổi tròn năm (`floor(time_length(ns %--% moc, 'year'))`) cho 3 người và gán vector độ dài 3 vào `ans`.",
            "library(lubridate)\nns <- ymd(c('2000-05-10', '2004-12-20', '1998-01-01'))\nmoc <- ymd('2026-06-01')\nans <- numeric(0)",
            'library(lubridate)\nns <- ymd(c("2000-05-10", "2004-12-20", "1998-01-01"))\nmoc <- ymd("2026-06-01")\nans <- floor(time_length(ns %--% moc, "year"))',
            hint="Dùng `floor(time_length(ns %--% moc, 'year'))` để tính chính xác kể cả năm nhuận.",
        ),
        num_prob(
            "R139", "Kiểm tra thời điểm nằm trong khoảng bằng %within%", TOPIC, "medium",
            "Cho các mốc giao dịch `gd <- ymd(c('2026-01-15', '2026-03-01', '2026-04-10', '2026-06-30', '2026-07-01'))`. Tạo khoảng thời gian Quý 2 (`q2 <- ymd('2026-04-01') %--% ymd('2026-06-30')`) và đếm số giao dịch nằm trong Quý 2 bằng `%within%`. Gán vào `ans`.",
            "library(lubridate)\ngd <- ymd(c('2026-01-15', '2026-03-01', '2026-04-10', '2026-06-30', '2026-07-01'))\nans <- 0",
            'library(lubridate)\ngd <- ymd(c("2026-01-15", "2026-03-01", "2026-04-10", "2026-06-30", "2026-07-01"))\nq2 <- ymd("2026-04-01") %--% ymd("2026-06-30")\nans <- sum(gd %within% q2)',
            hint="Dùng `gd %within% q2` rồi `sum()`.",
        ),
        num_prob(
            "R140", "Chuyển đổi múi giờ với with_tz() và trích giờ Việt Nam", TOPIC, "medium",
            "Cho thời điểm UTC `t_utc <- ymd_hms('2026-06-15 18:30:00', tz = 'UTC')`. Dùng `with_tz(..., tzone = 'Asia/Ho_Chi_Minh')` chuyển sang giờ Việt Nam (giữ nguyên khoảnh khắc thực tế) rồi trích ra `c(day(t_vn), hour(t_vn))` gán vào `ans`.",
            "library(lubridate)\nt_utc <- ymd_hms('2026-06-15 18:30:00', tz = 'UTC')\nans <- c(0, 0)",
            'library(lubridate)\nt_utc <- ymd_hms("2026-06-15 18:30:00", tz = "UTC")\nt_vn <- with_tz(t_utc, tzone = "Asia/Ho_Chi_Minh")\nans <- c(day(t_vn), hour(t_vn))',
            hint="UTC+7 đẩy 18:30 ngày 15 sang 01:30 ngày 16!",
        ),
        num_prob(
            "R141", "Đếm số năm nhuận bằng leap_year()", TOPIC, "easy",
            "Trong khoảng từ năm `1990` đến năm `2030` (bao gồm hai đầu), có bao nhiêu năm nhuận? Gán vào `ans`.",
            "library(lubridate)\nans <- 0",
            "library(lubridate)\nans <- sum(leap_year(1990:2030))",
            hint="Dùng `sum(leap_year(1990:2030))`.",
        ),
        df_prob(
            "R142", "Thống kê theo Quý (quarter) trên economics", TOPIC, "easy",
            "Trên `economics`, lọc `date >= ymd('2010-01-01') & date <= ymd('2014-12-31')`. Tạo cột `quy = quarter(date)` và tính `tb_uempmed = round(mean(uempmed), 2)` cho từng `quy` (1 đến 4), sắp theo `quy`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- economics |> filter(date >= ymd("2010-01-01"), date <= ymd("2014-12-31")) |> mutate(quy = quarter(date)) |> summarise(tb_uempmed = round(mean(uempmed), 2), .by = quy) |> arrange(quy)',
            hint="Dùng `quarter(date)` để lấy số quý 1..4.",
        ),
        # --- Part 3: forcats (R143 - R152) ---
        custom_prob(
            "R143", "Sắp xếp mức factor theo tần suất giảm dần với fct_infreq()", TOPIC, "easy",
            "Cho `kenh <- factor(c('App', 'Web', 'Web', 'Cua hang', 'Web', 'App'))`. Sắp xếp lại các `levels` của `kenh` theo tần suất xuất hiện giảm dần bằng `fct_infreq()`. Gán vector factor vào `ans`.",
            "library(forcats)\nkenh <- factor(c('App', 'Web', 'Web', 'Cua hang', 'Web', 'App'))\nans <- NULL",
            'library(forcats)\nkenh <- factor(c("App", "Web", "Web", "Cua hang", "Web", "App"))\nans <- fct_infreq(kenh)',
            """
check <- function(user_env, stdout, hidden_dir) {
  act <- get("ans", envir = user_env)
  if (!is.factor(act)) return(list(passed = FALSE, message = "`ans` phải là factor."))
  if (!identical(levels(act), c("Web", "App", "Cua hang")))
    return(list(passed = FALSE, message = paste("Levels hiện tại:", paste(levels(act), collapse=", "))))
  list(passed = TRUE, message = "Thứ tự levels theo tần suất chính xác!")
}
""",
            hint="Dùng `fct_infreq(kenh)`.",
        ),
        custom_prob(
            "R144", "Đưa một mức lên vị trí đầu tiên bằng fct_relevel()", TOPIC, "easy",
            "Cho `f <- factor(c('B', 'C', 'A', 'D', 'B'))`. Dùng `fct_relevel()` đưa mức `'C'` lên vị trí đầu tiên làm nhóm tham chiếu, giữ nguyên thứ tự các mức còn lại (`C, A, B, D`). Gán vào `ans`.",
            "library(forcats)\nf <- factor(c('B', 'C', 'A', 'D', 'B'))\nans <- NULL",
            'library(forcats)\nf <- factor(c("B", "C", "A", "D", "B"))\nans <- fct_relevel(f, "C")',
            """
check <- function(user_env, stdout, hidden_dir) {
  act <- get("ans", envir = user_env)
  if (!is.factor(act) || !identical(levels(act), c("C", "A", "B", "D")))
    return(list(passed = FALSE, message = paste("Levels hiện tại:", paste(levels(act), collapse=", "))))
  list(passed = TRUE, message = "fct_relevel() chính xác!")
}
""",
            hint="`fct_relevel(f, 'C')` đưa `'C'` lên đầu mà giữ nguyên trật tự các mức khác.",
        ),
        df_prob(
            "R145", "Gom nhóm mức nhỏ bằng fct_lump_n() trên gss_cat", TOPIC, "medium",
            "Từ `forcats::gss_cat`, dùng `fct_lump_n(relig, n = 4, other_level = 'Khac')` giữ lại 4 tôn giáo phổ biến nhất và dồn phần còn lại vào `'Khac'`. Đếm số quan sát theo nhóm mới `relig_nhom` (sắp xếp giảm dần bằng `count(relig_nhom, sort = TRUE)`). Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- gss_cat |> mutate(relig_nhom = fct_lump_n(relig, n = 4, other_level = "Khac")) |> count(relig_nhom, sort = TRUE)',
            hint="Dùng `fct_lump_n(relig, n = 4, other_level = 'Khac')`.",
        ),
        df_prob(
            "R146", "Gộp nhiều mức factor theo ý nghĩa bằng fct_collapse()", TOPIC, "medium",
            "Đọc `data/don_hang.csv`, chuẩn hóa `kenh` về chữ thường (`str_to_lower`) và biến `NA` thành `'khong_ro'` (`fct_na_value_to_level`). Sau đó dùng `fct_collapse()` gộp thành 3 nhóm:\n- `'Truc_tuyen'` = `c('web', 'app')`\n- `'San_TMĐT'` = `c('shopee', 'tiktok')`\n- `'Tai_quay'` = `'cua hang'`\nGiữ nguyên `'khong_ro'`. Đếm số đơn theo nhóm `nhom_kenh` (`count(nhom_kenh, sort = TRUE)`). Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(\n    kenh = str_to_lower(kenh) |> fct_na_value_to_level(level = "khong_ro"),\n    nhom_kenh = fct_collapse(kenh, Truc_tuyen = c("web", "app"), `San_TMDT` = c("shopee", "tiktok"), Tai_quay = "cua hang")\n  ) |>\n  count(nhom_kenh, sort = TRUE)',
            hint="Dùng `fct_na_value_to_level()` trước rồi `fct_collapse()`.",
            dataset=DS,
        ),
        custom_prob(
            "R147", "Đổi tên các mức factor bằng fct_recode()", TOPIC, "easy",
            "Cho `f <- factor(c('M', 'F', 'M', 'U'))`. Dùng `fct_recode()` đổi tên các mức: `'Nam' = 'M'`, `'Nu' = 'F'`, `'Khac' = 'U'`. Gán vào `ans`.",
            "library(forcats)\nf <- factor(c('M', 'F', 'M', 'U'))\nans <- NULL",
            'library(forcats)\nf <- factor(c("M", "F", "M", "U"))\nans <- fct_recode(f, Nam = "M", Nu = "F", Khac = "U")',
            """
check <- function(user_env, stdout, hidden_dir) {
  act <- get("ans", envir = user_env)
  if (!is.factor(act) || !identical(as.character(act), c("Nam", "Nu", "Nam", "Khac")))
    return(list(passed = FALSE, message = "Giá trị sau fct_recode chưa đúng."))
  list(passed = TRUE, message = "Đổi tên mức factor thành công!")
}
""",
            hint="Trong `fct_recode(f, 'Ten moi' = 'Ten cu')`, tên mới đứng bên trái dấu `=`.",
        ),
        custom_prob(
            "R148", "Loại bỏ các mức factor thừa sau khi lọc bằng fct_drop()", TOPIC, "easy",
            "Từ `iris`, lọc chỉ giữ 2 loài `'setosa'` và `'virginica'`. Dùng `fct_drop()` trên cột `Species` để bỏ mức `'versicolor'` không còn dữ liệu. Gán vector `levels(df$Species)` (không phải factor) vào `ans`.",
            "library(dplyr)\nlibrary(forcats)\nans <- character(0)",
            'library(dplyr)\nlibrary(forcats)\ndf <- iris |> filter(Species != "versicolor") |> mutate(Species = fct_drop(Species))\nans <- levels(df$Species)',
            """
check <- function(user_env, stdout, hidden_dir) {
  act <- get("ans", envir = user_env)
  if (!identical(act, c("setosa", "virginica")))
    return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "Đã loại mức thừa thành công bằng fct_drop()!")
}
""",
            hint="Sau `filter()`, mức bị lọc vẫn tồn tại trong `levels()` cho đến khi gọi `fct_drop()`.",
        ),
        custom_prob(
            "R149", "Sắp xếp mức factor theo giá trị trung vị của biến số (fct_reorder)", TOPIC, "medium",
            "Trên `mpg`, tạo factor `class_ord <- fct_reorder(mpg$class, mpg$hwy, .fun = median, .desc = TRUE)` (sắp xếp `class` theo trung vị `hwy` giảm dần). Gán vector `levels(class_ord)` vào `ans`.",
            "library(tidyverse)\nans <- character(0)",
            "library(tidyverse)\nclass_ord <- fct_reorder(mpg$class, mpg$hwy, .fun = median, .desc = TRUE)\nans <- levels(class_ord)",
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- levels(forcats::fct_reorder(ggplot2::mpg$class, ggplot2::mpg$hwy, .fun = median, .desc = TRUE))
  act <- get("ans", envir = user_env)
  if (!identical(act, exp)) return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "))))
  list(passed = TRUE, message = "fct_reorder() sắp xếp mức chính xác!")
}
""",
            hint="Dùng `fct_reorder(mpg$class, mpg$hwy, .fun = median, .desc = TRUE)`.",
        ),
        df_prob(
            "R150", "Đếm factor giữ nguyên cả mức có 0 quan sát (.drop = FALSE)", TOPIC, "medium",
            "Tạo factor `muc <- factor(c('A', 'A', 'C'), levels = c('A', 'B', 'C', 'D'))` bên trong tibble `df <- tibble(muc = muc)`. Dùng `count(df, muc, .drop = FALSE)` để giữ cả các mức `B` và `D` có `n = 0`. Gán vào `ans`.",
            "library(tidyverse)\ndf <- tibble(muc = factor(c('A', 'A', 'C'), levels = c('A', 'B', 'C', 'D')))\nans <- NULL",
            'library(tidyverse)\ndf <- tibble(muc = factor(c("A", "A", "C"), levels = c("A", "B", "C", "D")))\nans <- df |> count(muc, .drop = FALSE)',
            hint="Tham số `.drop = FALSE` trong `count()` bảo toàn các level có tần số 0.",
        ),
        num_prob(
            "R151", "Thang đo Likert có thứ tự trên don_hang.csv", TOPIC, "medium",
            "Đọc `data/don_hang.csv`. Chuyển `danh_gia` thành ordered factor theo thang đo tăng dần: `c('Rat khong hai long', 'Khong hai long', 'Binh thuong', 'Hai long', 'Rat hai long')`. Tính tỷ lệ (%) đơn hàng có đánh giá từ `'Hai long'` trở lên trong số các đơn **có đánh giá** (bỏ `NA`), làm tròn 2 chữ số. Gán vào `ans`.",
            "library(tidyverse)\nans <- 0",
            'library(tidyverse)\ndf <- read_csv("data/don_hang.csv", show_col_types = FALSE)\nlv <- c("Rat khong hai long", "Khong hai long", "Binh thuong", "Hai long", "Rat hai long")\ndg <- factor(df$danh_gia, levels = lv, ordered = TRUE)\nans <- round(mean(dg >= "Hai long", na.rm = TRUE) * 100, 2)',
            hint="Nhớ truyền `ordered = TRUE` và `na.rm = TRUE`.",
            dataset=DS,
        ),
        df_prob(
            "R152", "Xử lý NA thành mức hiển thị với fct_na_value_to_level()", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Biến cột `danh_gia` (có 1 `NA`) sao cho `NA` trở thành mức `'Chua danh gia'` bằng `fct_na_value_to_level()`, rồi đếm số đơn từng mức bằng `count(danh_gia, sort = TRUE)`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(danh_gia = fct_na_value_to_level(factor(danh_gia), level = "Chua danh gia")) |>\n  count(danh_gia, sort = TRUE)',
            hint="Dùng `fct_na_value_to_level(factor(danh_gia), level = 'Chua danh gia')`.",
            dataset=DS,
        ),
        # --- Part 4: Missing Values (tidyr / dplyr) (R153 - R160) ---
        df_prob(
            "R153", "Chuyển giá trị sentinel (-999, '') thành NA bằng na_if()", TOPIC, "easy",
            "Cho bảng `df <- tibble(id = 1:5, diem = c(8, -999, 7, -999, 9), ghi_chu = c('OK', '', 'Tot', 'N/A', ''))`. Dùng `na_if()` chuyển `-999` trong `diem` thành `NA`, và chuyển `''` cùng `'N/A'` trong `ghi_chu` thành `NA`. Gán vào `ans`.",
            "library(dplyr)\ndf <- tibble(id = 1:5, diem = c(8, -999, 7, -999, 9), ghi_chu = c('OK', '', 'Tot', 'N/A', ''))\nans <- NULL",
            'library(dplyr)\ndf <- tibble(id = 1:5, diem = c(8, -999, 7, -999, 9), ghi_chu = c("OK", "", "Tot", "N/A", ""))\nans <- df |> mutate(diem = na_if(diem, -999), ghi_chu = ghi_chu |> na_if("") |> na_if("N/A"))',
            hint="Có thể gọi nối tiếp `na_if('') |> na_if('N/A')`.",
        ),
        df_prob(
            "R154", "Loại dòng thiếu ở cột chỉ định với drop_na()", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Chỉ loại bỏ các dòng bị thiếu `doanh_thu` (giữ lại các dòng thiếu ở cột `kenh` hoặc `danh_gia` nếu `doanh_thu` có giá trị!), giữ 3 cột `ma_don`, `kenh`, `doanh_thu`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |> drop_na(doanh_thu) |> select(ma_don, kenh, doanh_thu)',
            hint="Truyền tên cột cụ thể `drop_na(doanh_thu)` để không làm mất oan các dòng thiếu ở cột khác.",
            dataset=DS,
        ),
        df_prob(
            "R155", "Thay thế NA có chủ đích bằng replace_na()", TOPIC, "easy",
            "Đọc `data/don_hang.csv`. Dùng `replace_na(list(doanh_thu = 0, kenh = 'Khac'))` thay `NA` ở hai cột này, sau đó tính lợi nhuận `loi_nhuan = doanh_thu - chi_phi`. Giữ 4 cột `ma_don`, `kenh`, `doanh_thu`, `loi_nhuan`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  replace_na(list(doanh_thu = 0, kenh = "Khac")) |>\n  mutate(loi_nhuan = doanh_thu - chi_phi) |>\n  select(ma_don, kenh, doanh_thu, loi_nhuan)',
            hint="`replace_na()` nhận một `list(ten_cot = gia_tri_thay_the)` khi áp dụng lên data frame.",
            dataset=DS,
        ),
        df_prob(
            "R156", "Ghép nguồn dự phòng không NA bằng coalesce()", TOPIC, "easy",
            "Cho bảng liên hệ `df <- tibble(ten = c('An', 'Binh', 'Chi', 'Dung'), sdt_chinh = c('0901', NA, NA, '0904'), sdt_phu = c('0911', '0912', NA, '0914'), sdt_nha = c('0281', '0282', '0283', NA))`. Tạo cột `sdt_lien_he = coalesce(sdt_chinh, sdt_phu, sdt_nha)` lấy số đầu tiên không `NA`. Giữ `ten` và `sdt_lien_he`. Gán vào `ans`.",
            "library(dplyr)\ndf <- tibble(ten = c('An', 'Binh', 'Chi', 'Dung'), sdt_chinh = c('0901', NA, NA, '0904'), sdt_phu = c('0911', '0912', NA, '0914'), sdt_nha = c('0281', '0282', '0283', NA))\nans <- NULL",
            'library(dplyr)\ndf <- tibble(ten = c("An", "Binh", "Chi", "Dung"), sdt_chinh = c("0901", NA, NA, "0904"), sdt_phu = c("0911", "0912", NA, "0914"), sdt_nha = c("0281", "0282", "0283", NA))\nans <- df |> mutate(sdt_lien_he = coalesce(sdt_chinh, sdt_phu, sdt_nha)) |> select(ten, sdt_lien_he)',
            hint="`coalesce(a, b, c)` chọn giá trị không-NA đầu tiên từ trái sang phải.",
        ),
        df_prob(
            "R157", "Điền giá trị từ dòng trên xuống với tidyr::fill()", TOPIC, "easy",
            "Bảng báo cáo kiểu Excel bị gộp ô tạo ra `NA` ở cột `khu_vuc`: `df <- tibble(khu_vuc = c('Bac', NA, NA, 'Nam', NA), thang = c(1, 2, 3, 1, 2), dt = c(10, 12, 15, 20, 22))`. Dùng `fill(khu_vuc, .direction = 'down')` để điền đầy cột `khu_vuc`. Gán vào `ans`.",
            "library(tidyr)\ndf <- tibble(khu_vuc = c('Bac', NA, NA, 'Nam', NA), thang = c(1, 2, 3, 1, 2), dt = c(10, 12, 15, 20, 22))\nans <- NULL",
            'library(tidyr)\ndf <- tibble(khu_vuc = c("Bac", NA, NA, "Nam", NA), thang = c(1, 2, 3, 1, 2), dt = c(10, 12, 15, 20, 22))\nans <- df |> fill(khu_vuc, .direction = "down")',
            hint="Dùng `tidyr::fill(khu_vuc, .direction = 'down')`.",
        ),
        df_prob(
            "R158", "Điền khuyết theo trung vị của từng nhóm (Group Imputation)", TOPIC, "medium",
            "Trên `airquality`, điền các giá trị `NA` ở cột `Ozone` bằng **trung vị `Ozone` của chính tháng (`Month`) đó** (dùng `if_else(is.na(Ozone), median(Ozone, na.rm = TRUE), Ozone)` với `.by = Month`). Sau đó tính `avg_ozone = round(mean(Ozone), 2)` theo từng `Month`. Gán vào `ans`.",
            "library(dplyr)\nans <- NULL",
            "library(dplyr)\nans <- airquality |>\n  mutate(Ozone = if_else(is.na(Ozone), median(Ozone, na.rm = TRUE), Ozone), .by = Month) |>\n  summarise(avg_ozone = round(mean(Ozone), 2), .by = Month) |>\n  arrange(Month)",
            hint="Tính `median(Ozone, na.rm = TRUE)` theo từng `.by = Month` trong `mutate()`.",
        ),
        df_prob(
            "R159", "Làm lộ và điền NA ngầm (Implicit Missing) bằng complete()", TOPIC, "medium",
            "Cho bảng doanh thu bị thiếu dòng: `df <- tibble(chi_nhanh = c('Q1', 'Q1', 'Q3', 'Q3'), quy = c(1L, 3L, 1L, 2L), dt = c(100, 150, 80, 90))`. Dùng `complete(chi_nhanh, quy = 1:3, fill = list(dt = 0))` để bổ sung đầy đủ 6 tổ hợp `(chi_nhanh, quy)` và điền `0` cho quý không phát sinh doanh thu. Gán vào `ans`.",
            "library(tidyr)\ndf <- tibble(chi_nhanh = c('Q1', 'Q1', 'Q3', 'Q3'), quy = c(1L, 3L, 1L, 2L), dt = c(100, 150, 80, 90))\nans <- NULL",
            'library(tidyr)\ndf <- tibble(chi_nhanh = c("Q1", "Q1", "Q3", "Q3"), quy = c(1L, 3L, 1L, 2L), dt = c(100, 150, 80, 90))\nans <- df |> complete(chi_nhanh, quy = 1:3, fill = list(dt = 0))',
            hint="Dùng `complete(chi_nhanh, quy = 1:3, fill = list(dt = 0))`.",
        ),
        df_prob(
            "R160", "Pipeline làm sạch toàn diện đơn hàng thương mại điện tử", TOPIC, "hard",
            "Đọc `data/don_hang.csv`. Thực hiện toàn bộ chuỗi làm sạch:\n1. Chuẩn hóa `khach_hang` (`str_squish |> str_to_title`), `kenh` (`str_to_lower`, thay `NA` bằng `'khac'`).\n2. Chuyển `ngay_dat` sang `Date` (`dmy`), trích `thang = month(ngay_dat)`.\n3. Điền `NA` của `doanh_thu` bằng trung vị `doanh_thu` toàn bảng.\n4. Tính `loi_nhuan = doanh_thu - chi_phi`.\n5. Tổng hợp theo `thang`: `so_don = n()`, `tong_ln = sum(loi_nhuan)`. Sắp theo `thang`. Gán vào `ans`.",
            "library(tidyverse)\nans <- NULL",
            'library(tidyverse)\nans <- read_csv("data/don_hang.csv", show_col_types = FALSE) |>\n  mutate(\n    khach_hang = khach_hang |> str_squish() |> str_to_title(),\n    kenh = replace_na(str_to_lower(kenh), "khac"),\n    ngay_dat = dmy(ngay_dat),\n    thang = month(ngay_dat),\n    doanh_thu = if_else(is.na(doanh_thu), median(doanh_thu, na.rm = TRUE), doanh_thu),\n    loi_nhuan = doanh_thu - chi_phi\n  ) |>\n  summarise(so_don = n(), tong_ln = sum(loi_nhuan), .by = thang) |>\n  arrange(thang)',
            hint="Kết hợp `stringr`, `lubridate`, `replace_na`, `if_else` và `summarise(.by = thang)`.",
            dataset=DS,
        ),
    ]

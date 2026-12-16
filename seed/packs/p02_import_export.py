"""Topic 02: Nạp & Xuất Dữ Liệu (25 problems: R041 - R065)."""
from seed.packs import custom_prob, df_prob, num_prob

TOPIC = "02. Nạp & Xuất Dữ Liệu"
DS = "io_basic"


def build_problems() -> list[dict]:
    return [
        df_prob(
            "R041", "Đọc tệp CSV chuẩn với readr::read_csv()", TOPIC, "easy",
            "Đọc tệp `data/sinhvien.csv` bằng `readr::read_csv()` (với `show_col_types = FALSE`) và gán bảng kết quả vào `ans`.",
            "library(readr)\n# Đọc data/sinhvien.csv\nans <- NULL",
            'library(readr)\nans <- read_csv("data/sinhvien.csv", show_col_types = FALSE)',
            hint="Dùng `read_csv(\"data/sinhvien.csv\", show_col_types = FALSE)`.",
            dataset=DS,
        ),
        df_prob(
            "R042", "Đọc tệp CSV kiểu châu Âu/Việt Nam (dấu ; và ,)", TOPIC, "easy",
            "Tệp `data/doanhthu_vn.csv` dùng dấu chấm phẩy `;` để phân cách cột và dấu phẩy `,` cho phần thập phân. Đọc đúng tệp này (đảm bảo `doanh_thu` và `ty_le_tang` là kiểu số) và gán vào `ans`.",
            "library(readr)\n# Đọc data/doanhthu_vn.csv\nans <- NULL",
            'library(readr)\nans <- read_csv2("data/doanhthu_vn.csv", show_col_types = FALSE)',
            hint="Dùng `read_csv2()` (hoặc `read_delim(..., delim = ';', locale = locale(decimal_mark = ','))`).",
            dataset=DS,
        ),
        df_prob(
            "R043", "Đọc tệp TSV phân cách bằng Tab", TOPIC, "easy",
            "Đọc tệp `data/sinhvien.tsv` bằng `read_tsv()` và chỉ giữ lại 3 cột `mssv`, `ho_ten`, `diem_r`. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nans <- read_tsv("data/sinhvien.tsv", show_col_types = FALSE) |> select(mssv, ho_ten, diem_r)',
            hint="Dùng `read_tsv()` kết hợp `col_select = c(mssv, ho_ten, diem_r)` hoặc `select()`.",
            dataset=DS,
        ),
        df_prob(
            "R044", "Đọc tệp phân cách tùy ý không có dòng tiêu đề", TOPIC, "easy",
            "Tệp `data/sanpham_noheader.txt` phân cách bằng dấu `|` và **không có dòng tiêu đề**. Hãy đọc tệp này với tên cột `c('ma_sp', 'ten_sp', 'gia', 'ton_kho')` và gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_delim("data/sanpham_noheader.txt", delim = "|", col_names = c("ma_sp", "ten_sp", "gia", "ton_kho"), show_col_types = FALSE)',
            hint="Dùng `read_delim(..., delim = '|', col_names = c(...))`.",
            dataset=DS,
        ),
        df_prob(
            "R045", "Bỏ qua các dòng tiêu đề chú thích (skip)", TOPIC, "easy",
            "Tệp `data/baocao_skip.csv` có 3 dòng chú thích ở đầu tệp bắt đầu bằng `#`. Hãy đọc bảng dữ liệu chuẩn bằng tham số `skip = 3` (hoặc `comment = '#'`) và gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_csv("data/baocao_skip.csv", skip = 3, show_col_types = FALSE)',
            hint="Dùng `skip = 3` trong `read_csv()`.",
            dataset=DS,
        ),
        df_prob(
            "R046", "Giới hạn số dòng đọc (n_max)", TOPIC, "easy",
            "Đọc đúng `4` dòng dữ liệu đầu tiên từ tệp `data/sinhvien.csv` bằng tham số `n_max = 4` và gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_csv("data/sinhvien.csv", n_max = 4, show_col_types = FALSE)',
            hint="Truyền `n_max = 4` vào `read_csv()`.",
            dataset=DS,
        ),
        df_prob(
            "R047", "Khai báo các ký hiệu NA đội lốt khi đọc CSV", TOPIC, "easy",
            'Tệp `data/nhanvien_na.csv` chứa các giá trị thiếu ngụy trang là `""`, `"N/A"`, `"-"`, và `"khong ro"`. Hãy đọc tệp sao cho tất cả các ký hiệu trên trở thành `NA` thực sự và cột `luong`, `thuong` có kiểu số. Gán vào `ans`.',
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_csv("data/nhanvien_na.csv", na = c("", "N/A", "-", "khong ro"), show_col_types = FALSE)',
            hint="Dùng `na = c(\"\", \"N/A\", \"-\", \"khong ro\")` ngay trong `read_csv()`.",
            dataset=DS,
        ),
        df_prob(
            "R048", "Chỉ định cột cần đọc và bỏ qua cột với col_types", TOPIC, "medium",
            "Đọc tệp `data/sinhvien.csv`, nhưng **chỉ đọc** các cột `mssv` (character), `khoa` (character), `diem_r` (double) và bỏ qua các cột còn lại. Gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_csv("data/sinhvien.csv", col_types = cols_only(mssv = col_character(), khoa = col_character(), diem_r = col_double()))',
            hint="Dùng `col_types = cols_only(...)` hoặc `col_select = c(mssv, khoa, diem_r)`.",
            dataset=DS,
        ),
        df_prob(
            "R049", "Ép kiểu số nguyên (integer) khi nạp CSV", TOPIC, "easy",
            "Đọc tệp `data/sinhvien.csv` sao cho cột `tin_chi` có kiểu `integer` (không phải `double`), giữ nguyên tất cả các cột. Gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nans <- read_csv("data/sinhvien.csv", col_types = cols(tin_chi = col_integer(), .default = col_guess()))',
            hint="Dùng `col_types = cols(tin_chi = col_integer())`.",
            dataset=DS,
        ),
        df_prob(
            "R050", "Phân tích số định dạng Việt Nam (1.250.000,50)", TOPIC, "medium",
            "Đọc tệp `data/hoadon_vn.csv`. Cột `so_tien` đang ở dạng chuỗi kiểu Việt Nam (`\"1.250.000,50\"`) và `chiet_khau` có dấu `%` (`\"5%\"`). Hãy chuyển cả hai cột thành kiểu số (với `chiet_khau` thành `5, 10, 0, 12`) và thêm cột `thanh_tien = so_tien * (1 - chiet_khau / 100)`. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nans <- read_csv("data/hoadon_vn.csv", show_col_types = FALSE) |>\n  mutate(\n    so_tien = parse_number(so_tien, locale = locale(grouping_mark = ".", decimal_mark = ",")),\n    chiet_khau = parse_number(chiet_khau),\n    thanh_tien = so_tien * (1 - chiet_khau / 100)\n  )',
            hint="Dùng `parse_number(..., locale = locale(grouping_mark = '.', decimal_mark = ','))`.",
            dataset=DS,
        ),
        df_prob(
            "R051", "Đọc đồng loạt nhiều tệp CSV trong thư mục", TOPIC, "medium",
            "Thư mục `data/thang/` chứa 3 tệp `T01.csv`, `T02.csv`, `T03.csv` có cùng cấu trúc cột. Hãy đọc và gộp toàn bộ 3 tệp thành một bảng duy nhất (sắp xếp đường dẫn tăng dần), không thêm cột id. Gán vào `ans`.",
            "library(readr)\nans <- NULL",
            'library(readr)\nfiles <- sort(list.files("data/thang", pattern = "\\\\.csv$", full.names = TRUE))\nans <- read_csv(files, show_col_types = FALSE)',
            hint="Dùng `list.files('data/thang', pattern = '\\\\.csv$', full.names = TRUE)` truyền thẳng vào `read_csv()`.",
            dataset=DS,
        ),
        df_prob(
            "R052", "Đọc nhiều tệp CSV kèm cột tên tệp nguồn", TOPIC, "medium",
            "Đọc gộp tất cả các tệp `.csv` trong `data/thang/`, đồng thời tạo cột `tep_nguon` chỉ chứa **tên file** (vd `'T01.csv'`, `'T02.csv'`, `'T03.csv'`) ở vị trí đầu tiên. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nfiles <- sort(list.files("data/thang", pattern = "\\\\.csv$", full.names = TRUE))\nans <- read_csv(files, id = "tep_nguon", show_col_types = FALSE) |>\n  mutate(tep_nguon = basename(tep_nguon))',
            hint="Dùng tham số `id = 'tep_nguon'` trong `read_csv()`, sau đó rút gọn đường dẫn bằng `basename()`.",
            dataset=DS,
        ),
        df_prob(
            "R053", "Đọc tệp nhị phân chuẩn R (.rds)", TOPIC, "easy",
            "Đọc đối tượng bảng từ tệp `data/sinhvien.rds` bằng `readRDS()`, lọc sinh viên thuộc khoa `'CNTT'`, và gán vào `ans`.",
            "library(dplyr)\nans <- NULL",
            'library(dplyr)\nans <- readRDS("data/sinhvien.rds") |> filter(khoa == "CNTT")',
            hint="Dùng `readRDS(\"data/sinhvien.rds\")` — ưu tiên hơn `load()` vì gán tường minh vào biến.",
            dataset=DS,
        ),
        df_prob(
            "R054", "Đọc mảng đối tượng JSON thành Data Frame", TOPIC, "easy",
            "Đọc tệp `data/sinhvien.json` bằng `jsonlite::fromJSON()` và tính điểm trung bình `tb = (diem_r + diem_sql) / 2` cho từng sinh viên. Chỉ giữ 3 cột `mssv`, `ho_ten`, `tb`, gán vào `ans`.",
            "library(jsonlite)\nlibrary(dplyr)\nans <- NULL",
            'library(jsonlite)\nlibrary(dplyr)\nans <- fromJSON("data/sinhvien.json") |>\n  mutate(tb = (diem_r + diem_sql) / 2) |>\n  select(mssv, ho_ten, tb)',
            hint="`jsonlite::fromJSON()` tự động chuyển mảng đối tượng JSON cùng cấu trúc thành `data.frame`.",
            dataset=DS,
        ),
        df_prob(
            "R055", "Trích xuất bảng từ đối tượng JSON lồng nhau", TOPIC, "medium",
            "Tệp `data/congty.json` có cấu trúc gồm các khóa `cong_ty`, `nam`, và `nhan_su` (mảng nhân sự). Hãy đọc tệp này, trích xuất bảng `nhan_su`, thêm cột `nam` lấy từ trường `nam` của JSON, và gán vào `ans`.",
            "library(jsonlite)\nlibrary(dplyr)\nans <- NULL",
            'library(jsonlite)\nlibrary(dplyr)\nobj <- fromJSON("data/congty.json")\nans <- obj$nhan_su |> mutate(nam = obj$nam)',
            hint="Sau `obj <- fromJSON(...)`, truy cập `obj$nhan_su` và `obj$nam`.",
            dataset=DS,
        ),
        num_prob(
            "R056", "Kiểm tra số giá trị thiếu NA sau khi nạp dữ liệu", TOPIC, "easy",
            "Đọc `data/nhanvien_na.csv` với `na = c(\"\", \"N/A\", \"-\", \"khong ro\")`. Tính tổng số ô `NA` trong toàn bộ bảng dữ liệu và gán vào `ans`.",
            "library(readr)\nans <- 0",
            'library(readr)\ndf <- read_csv("data/nhanvien_na.csv", na = c("", "N/A", "-", "khong ro"), show_col_types = FALSE)\nans <- sum(is.na(df))',
            hint="Dùng `sum(is.na(df))` để đếm tổng ô `NA` trên cả bảng.",
            dataset=DS,
        ),
        num_prob(
            "R057", "Tính tổng doanh thu từ tệp CSV châu Âu", TOPIC, "easy",
            "Đọc `data/doanhthu_vn.csv` (phân cách `;`, thập phân `,`). Tính tổng `doanh_thu` của riêng chi nhánh `'Thu Duc'` và gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- 0",
            'library(readr)\nlibrary(dplyr)\ndf <- read_csv2("data/doanhthu_vn.csv", show_col_types = FALSE)\nans <- sum(df$doanh_thu[df$chi_nhanh == "Thu Duc"])',
            hint="Dùng `read_csv2()` trước khi lọc `chi_nhanh == 'Thu Duc'`.",
            dataset=DS,
        ),
        num_prob(
            "R058", "Đọc chuỗi CSV trực tiếp từ bộ nhớ với I()", TOPIC, "medium",
            "Cho chuỗi CSV trong biến:\n```r\ntxt <- 'sp,sl,gia\\nA,3,100\\nB,5,200\\nC,2,150'\n```\nĐọc chuỗi này bằng `read_csv(I(txt), show_col_types = FALSE)` và tính tổng doanh thu `sum(sl * gia)` gán vào `ans`.",
            'library(readr)\ntxt <- "sp,sl,gia\\nA,3,100\\nB,5,200\\nC,2,150"\nans <- 0',
            'library(readr)\ntxt <- "sp,sl,gia\\nA,3,100\\nB,5,200\\nC,2,150"\ndf <- read_csv(I(txt), show_col_types = FALSE)\nans <- sum(df$sl * df$gia)',
            hint="Từ `readr 2.0`, bọc chuỗi văn bản bằng `I(txt)` để đọc trực tiếp như tệp.",
        ),
        custom_prob(
            "R059", "Xuất bảng dữ liệu ra tệp CSV chuẩn (write_csv)", TOPIC, "easy",
            "Đọc `data/sinhvien.csv`, lọc sinh viên có `diem_r >= 8.0`, rồi xuất kết quả ra tệp `ket_qua.csv` ở thư mục làm việc hiện tại bằng `readr::write_csv()`.",
            "library(readr)\nlibrary(dplyr)\n# Lọc diem_r >= 8.0 và ghi ra ket_qua.csv\n",
            'library(readr)\nlibrary(dplyr)\ndf <- read_csv("data/sinhvien.csv", show_col_types = FALSE) |> filter(diem_r >= 8.0)\nwrite_csv(df, "ket_qua.csv")',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!file.exists("ket_qua.csv")) return(list(passed = FALSE, message = "Không tìm thấy tệp `ket_qua.csv`."))
  out <- readr::read_csv("ket_qua.csv", show_col_types = FALSE)
  if (nrow(out) != 4 || !all(out$diem_r >= 8.0)) return(list(passed = FALSE, message = "Nội dung `ket_qua.csv` chưa đúng (cần 4 sinh viên có diem_r >= 8.0)."))
  list(passed = TRUE, message = "Xuất tệp `ket_qua.csv` thành công và chính xác!")
}
""",
            hint="Dùng `write_csv(df, 'ket_qua.csv')`.",
            dataset=DS,
        ),
        custom_prob(
            "R060", "Lưu và đọc lại đối tượng Factor qua tệp RDS", TOPIC, "easy",
            "Đọc `data/sinhvien.csv`, chuyển cột `khoa` thành `factor` với thứ tự levels `c('CNTT', 'KT', 'QTKD')`, lưu bảng này ra tệp `sv_factor.rds` bằng `saveRDS()`. Sau đó đọc lại vào biến `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\ndf <- read_csv("data/sinhvien.csv", show_col_types = FALSE) |>\n  mutate(khoa = factor(khoa, levels = c("CNTT", "KT", "QTKD")))\nsaveRDS(df, "sv_factor.rds")\nans <- readRDS("sv_factor.rds")',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!file.exists("sv_factor.rds")) return(list(passed = FALSE, message = "Chưa tạo tệp `sv_factor.rds`."))
  obj <- readRDS("sv_factor.rds")
  if (!is.factor(obj$khoa) || !identical(levels(obj$khoa), c("CNTT", "KT", "QTKD")))
    return(list(passed = FALSE, message = "Cột `khoa` trong RDS phải là factor với levels CNTT, KT, QTKD."))
  if (!exists("ans", envir = user_env) || !identical(get("ans", envir = user_env), obj))
    return(list(passed = FALSE, message = "Chưa đọc lại tệp RDS vào biến `ans`."))
  list(passed = TRUE, message = "Lưu và nạp RDS bảo toàn kiểu factor thành công!")
}
""",
            hint="`.rds` bảo toàn nguyên vẹn kiểu `factor` và thứ tự `levels`, điều mà CSV không làm được.",
            dataset=DS,
        ),
        custom_prob(
            "R061", "Xuất báo cáo tổng hợp sang JSON đẹp (write_json)", TOPIC, "medium",
            "Đọc `data/baocao_skip.csv` (bỏ 3 dòng đầu), tính tổng `doanh_so` và tổng `don_hang` theo từng `khu_vuc` (sắp xếp theo `khu_vuc` tăng dần), rồi xuất bảng kết quả sang tệp `tong_hop.json` bằng `jsonlite::write_json(..., pretty = TRUE)`.",
            "library(readr)\nlibrary(dplyr)\nlibrary(jsonlite)\n",
            'library(readr)\nlibrary(dplyr)\nlibrary(jsonlite)\nres <- read_csv("data/baocao_skip.csv", skip = 3, show_col_types = FALSE) |>\n  summarise(doanh_so = sum(doanh_so), don_hang = sum(don_hang), .by = khu_vuc) |>\n  arrange(khu_vuc)\nwrite_json(res, "tong_hop.json", pretty = TRUE)',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!file.exists("tong_hop.json")) return(list(passed = FALSE, message = "Không tìm thấy `tong_hop.json`."))
  df <- jsonlite::fromJSON("tong_hop.json")
  if (!is.data.frame(df) || nrow(df) != 3) return(list(passed = FALSE, message = "File JSON cần chứa mảng 3 khu vực."))
  if (!all(c("khu_vuc", "doanh_so", "don_hang") %in% names(df))) return(list(passed = FALSE, message = "Thiếu cột yêu cầu trong JSON."))
  nam <- df[df$khu_vuc == "Nam", ]
  if (abs(nam$doanh_so - 930.5) > 1e-3 || nam$don_hang != 270) return(list(passed = FALSE, message = "Sai tổng hợp cho khu vực Nam."))
  list(passed = TRUE, message = "Xuất `tong_hop.json` chính xác!")
}
""",
            hint="Dùng `skip = 3`, `summarise(.by = khu_vuc)` và `write_json(..., pretty = TRUE)`.",
            dataset=DS,
        ),
        df_prob(
            "R062", "Gộp dữ liệu tháng và tổng hợp doanh thu từng chi nhánh", TOPIC, "medium",
            "Đọc gộp 3 tệp trong `data/thang/` (`T01.csv`–`T03.csv`), tính `doanh_thu = so_luong * don_gia`, sau đó tổng hợp `tong_doanh_thu = sum(doanh_thu)` theo từng `chi_nhanh` và sắp xếp giảm dần theo `tong_doanh_thu`. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nfiles <- sort(list.files("data/thang", pattern = "\\\\.csv$", full.names = TRUE))\nans <- read_csv(files, show_col_types = FALSE) |>\n  mutate(doanh_thu = so_luong * don_gia) |>\n  summarise(tong_doanh_thu = sum(doanh_thu), .by = chi_nhanh) |>\n  arrange(desc(tong_doanh_thu))',
            hint="Nối `list.files()` → `read_csv()` → `mutate()` → `summarise(.by = chi_nhanh)` → `arrange(desc(...))`.",
            dataset=DS,
        ),
        df_prob(
            "R063", "Tính tỷ trọng giá trị tồn kho từ tệp không tiêu đề", TOPIC, "medium",
            "Đọc tệp `data/sanpham_noheader.txt` (dấu `|`, không tiêu đề, cột `ma_sp`, `ten_sp`, `gia`, `ton_kho`). Thêm cột `gia_tri = gia * ton_kho` và `ty_trong = round(gia_tri / sum(gia_tri) * 100, 2)`, sắp xếp giảm dần theo `gia_tri`. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nans <- read_delim("data/sanpham_noheader.txt", delim = "|", col_names = c("ma_sp", "ten_sp", "gia", "ton_kho"), show_col_types = FALSE) |>\n  mutate(gia_tri = gia * ton_kho, ty_trong = round(gia_tri / sum(gia_tri) * 100, 2)) |>\n  arrange(desc(gia_tri))',
            hint="Đặt đúng `delim = '|'` và `col_names` khi đọc tệp.",
            dataset=DS,
        ),
        df_prob(
            "R064", "Nạp CSV có NA đội lốt và tính lương trung bình theo phòng", TOPIC, "medium",
            "Đọc `data/nhanvien_na.csv` (nhận diện đúng các ký hiệu NA: `\"\"`, `\"N/A\"`, `\"-\"`, `\"khong ro\"`). Tính `so_nv = n()`, `luong_tb = mean(luong, na.rm = TRUE)` và `thuong_tb = mean(thuong, na.rm = TRUE)` cho từng `phong`, sắp xếp theo tên `phong` tăng dần. Gán vào `ans`.",
            "library(readr)\nlibrary(dplyr)\nans <- NULL",
            'library(readr)\nlibrary(dplyr)\nans <- read_csv("data/nhanvien_na.csv", na = c("", "N/A", "-", "khong ro"), show_col_types = FALSE) |>\n  summarise(so_nv = n(), luong_tb = mean(luong, na.rm = TRUE), thuong_tb = mean(thuong, na.rm = TRUE), .by = phong) |>\n  arrange(phong)',
            hint="Khai báo tham số `na = c(...)` ngay trong `read_csv()` để các cột số tự nhận đúng kiểu.",
            dataset=DS,
        ),
        num_prob(
            "R065", "So sánh dữ liệu đọc từ CSV và JSON cùng nguồn", TOPIC, "hard",
            "Đọc cả `data/sinhvien.csv` và `data/sinhvien.json`. Kiểm tra xem tổng `diem_r` và tổng `diem_sql` của hai nguồn có khớp nhau hay không. Gán vào `ans` vector độ dài 2 gồm `c(tong_r_csv - tong_r_json, tong_sql_csv + tong_sql_json)`.",
            "library(readr)\nlibrary(jsonlite)\nans <- c(0, 0)",
            'library(readr)\nlibrary(jsonlite)\nd1 <- read_csv("data/sinhvien.csv", show_col_types = FALSE)\nd2 <- fromJSON("data/sinhvien.json")\nans <- c(sum(d1$diem_r) - sum(d2$diem_r), sum(d1$diem_sql) + sum(d2$diem_sql))',
            hint="Đọc cả hai tệp rồi thực hiện phép toán trên cột `diem_r` và `diem_sql`.",
            dataset=DS,
        ),
    ]

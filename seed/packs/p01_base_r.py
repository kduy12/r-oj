"""Topic 01: R Cơ Bản (40 problems: R001 - R040)."""
from seed.packs import custom_prob, df_prob, exact_prob, num_prob

TOPIC = "01. R Cơ Bản"


def build_problems() -> list[dict]:
    return [
        # --- Exact Output & Arithmetic / Basic Types (R001 - R006) ---
        exact_prob(
            "R001", "In thông điệp chào mừng và phép tính cơ bản", TOPIC, "easy",
            "In ra đúng 2 dòng bằng `cat()`:\n- Dòng 1: `Hoc lap trinh R`\n- Dòng 2: kết quả của `2^10 + 15 %% 4`",
            '# Viết lệnh cat() của bạn\n',
            'cat("Hoc lap trinh R\\n")\ncat(2^10 + 15 %% 4, "\\n", sep = "")',
            "Hoc lap trinh R\n1027",
            hint="Dùng `^` cho lũy thừa, `%%` cho phép chia lấy dư, và `\\n` để xuống dòng.",
        ),
        num_prob(
            "R002", "Chia lấy phần nguyên và phần dư", TOPIC, "easy",
            "Cho `tong_phut <- 385`. Hãy tính vector độ dài 2 `ans <- c(gio, phut_du)` biểu diễn số giờ nguyên và số phút lẻ còn lại.",
            "tong_phut <- 385\n# Tính ans <- c(gio, phut_du)\nans <- c(0, 0)",
            "tong_phut <- 385\nans <- c(tong_phut %/% 60, tong_phut %% 60)",
            hint="Dùng toán tử `%/%` (chia lấy nguyên) và `%%` (chia lấy dư).",
        ),
        exact_prob(
            "R003", "Kiểm tra ép kiểu ngầm định (Coercion)", TOPIC, "easy",
            "Tạo 3 vector:\n- `v1 <- c(TRUE, 2L, 3.5)`\n- `v2 <- c(FALSE, 5L)`\n- `v3 <- c(10, 'R', TRUE)`\n\nIn ra kiểu (`class()`) của 3 vector trên 3 dòng riêng biệt bằng `cat()`.",
            "v1 <- c(TRUE, 2L, 3.5)\nv2 <- c(FALSE, 5L)\nv3 <- c(10, 'R', TRUE)\n# In class của từng vector\n",
            'v1 <- c(TRUE, 2L, 3.5)\nv2 <- c(FALSE, 5L)\nv3 <- c(10, "R", TRUE)\ncat(class(v1), class(v2), class(v3), sep = "\\n")',
            "numeric\ninteger\ncharacter",
            hint="Thứ tự ép kiểu ngầm định trong R: `logical < integer < double (numeric) < character`.",
        ),
        num_prob(
            "R004", "Chuyển đổi logical thành tỷ lệ đạt", TOPIC, "easy",
            "Cho vector điểm `diem <- c(4.5, 7.0, 8.5, 3.2, 6.0, 9.1, 5.0, 4.9)`. Không dùng vòng lặp, hãy tính:\n`ans <- c(so_dat, ty_le_dat)` với điều kiện đạt là `diem >= 5.0`.",
            "diem <- c(4.5, 7.0, 8.5, 3.2, 6.0, 9.1, 5.0, 4.9)\nans <- c(0, 0)",
            "diem <- c(4.5, 7.0, 8.5, 3.2, 6.0, 9.1, 5.0, 4.9)\nans <- c(sum(diem >= 5.0), mean(diem >= 5.0))",
            hint="Trong phép toán số học của R, `TRUE = 1` và `FALSE = 0`, nên `sum(cond)` đếm số lượng và `mean(cond)` tính tỷ lệ.",
        ),
        num_prob(
            "R005", "Tạo dãy số với seq() và rep()", TOPIC, "easy",
            "Tạo `v1` là dãy số từ `5` đến `50` bước nhảy `5` bằng `seq()`. Tạo `v2` lặp lại `c(1, 2)` đủ để cùng độ dài với `v1` (5 lần). Gán `ans <- v1 * v2`.",
            "# Dùng seq() và rep()\nans <- 0",
            "v1 <- seq(5, 50, by = 5)\nv2 <- rep(c(1, 2), times = 5)\nans <- v1 * v2",
            hint="Dùng `seq(5, 50, by = 5)` và `rep(c(1, 2), times = 5)`.",
        ),
        num_prob(
            "R006", "Xử lý giá trị đặc biệt NA, NaN và Inf", TOPIC, "easy",
            "Cho vector `x <- c(10, NA, 20, 0/0, 30, 1/0, 40)`. Hãy lọc chỉ giữ các phần tử hữu hạn (loại `NA`, `NaN`, `Inf`) rồi tính trung bình cộng gán vào `ans`.",
            "x <- c(10, NA, 20, 0/0, 30, 1/0, 40)\nans <- 0",
            "x <- c(10, NA, 20, 0/0, 30, 1/0, 40)\nans <- mean(x[is.finite(x)])",
            hint="Hàm `is.finite(x)` trả về `TRUE` chỉ cho các số hữu hạn (loại cả `NA`, `NaN`, `Inf`, `-Inf`).",
        ),
        # --- Vector Indexing, Names, Vectorization (R007 - R014) ---
        num_prob(
            "R007", "Truy cập phần tử vector theo chỉ số âm", TOPIC, "easy",
            "Cho `x <- c(12, 5, 19, 8, 25, 3, 14)`. Hãy loại bỏ phần tử đầu tiên và phần tử cuối cùng của `x`, rồi tính tổng các phần tử còn lại gán vào `ans`.",
            "x <- c(12, 5, 19, 8, 25, 3, 14)\nans <- 0",
            "x <- c(12, 5, 19, 8, 25, 3, 14)\nans <- sum(x[-c(1, length(x))])",
            hint="Dùng chỉ số âm `x[-c(1, length(x))]` để bỏ phần tử đầu và cuối.",
        ),
        num_prob(
            "R008", "Đặt tên vector và lọc theo điều kiện", TOPIC, "easy",
            "Cho `diem <- c(An = 8.5, Binh = 6.2, Chi = 9.0, Dung = 7.4, Giang = 8.1)`. Hãy lọc các sinh viên có `diem >= 8.0` và sắp xếp giảm dần theo điểm. Gán vector có tên kết quả vào `ans`.",
            "diem <- c(An = 8.5, Binh = 6.2, Chi = 9.0, Dung = 7.4, Giang = 8.1)\nans <- numeric(0)",
            "diem <- c(An = 8.5, Binh = 6.2, Chi = 9.0, Dung = 7.4, Giang = 8.1)\nans <- sort(diem[diem >= 8.0], decreasing = TRUE)",
            check_names=True,
            hint="Dùng logical indexing `diem[diem >= 8.0]` kết hợp `sort(..., decreasing = TRUE)`.",
        ),
        num_prob(
            "R009", "Tính điểm trung bình có trọng số (Vectorization)", TOPIC, "easy",
            "Một sinh viên có điểm 4 môn `diem <- c(8.0, 7.5, 9.0, 6.5)` và số tín chỉ tương ứng `tc <- c(3, 4, 3, 2)`. Tính điểm trung bình có trọng số (GPA) làm tròn 4 chữ số (hoặc giữ nguyên số thực) gán vào `ans`.",
            "diem <- c(8.0, 7.5, 9.0, 6.5)\ntc <- c(3, 4, 3, 2)\nans <- 0",
            "diem <- c(8.0, 7.5, 9.0, 6.5)\ntc <- c(3, 4, 3, 2)\nans <- sum(diem * tc) / sum(tc)",
            hint="Dùng `sum(diem * tc) / sum(tc)` hoặc `weighted.mean(diem, tc)`.",
        ),
        num_prob(
            "R010", "Thay thế giá trị thiếu NA bằng trung vị", TOPIC, "easy",
            "Cho `x <- c(12, NA, 18, 25, NA, 30, 15)`. Hãy thay tất cả phần tử `NA` trong `x` bằng trung vị (`median`) của các giá trị không thiếu, rồi gán vector mới vào `ans`.",
            "x <- c(12, NA, 18, 25, NA, 30, 15)\nans <- x",
            "x <- c(12, NA, 18, 25, NA, 30, 15)\nx[is.na(x)] <- median(x, na.rm = TRUE)\nans <- x",
            hint="Dùng `x[is.na(x)] <- median(x, na.rm = TRUE)`.",
        ),
        num_prob(
            "R011", "Chuẩn hóa Min-Max cho vector số", TOPIC, "easy",
            "Cho `v <- c(20, 35, 50, 65, 80, 100)`. Hãy chuẩn hóa `v` về đoạn `[0, 1]` theo công thức `(v - min(v)) / (max(v) - min(v))` và gán vào `ans`.",
            "v <- c(20, 35, 50, 65, 80, 100)\nans <- numeric(0)",
            "v <- c(20, 35, 50, 65, 80, 100)\nans <- (v - min(v)) / (max(v) - min(v))",
            hint="Phép toán trong R tự động vector hóa trên toàn bộ vector `v`.",
        ),
        num_prob(
            "R012", "Tính tăng trưởng phần trăm giữa hai kỳ liên tiếp", TOPIC, "medium",
            "Cho doanh thu 6 tháng `dt <- c(100, 120, 114, 140, 168, 160)`. Hãy tính vector tỷ lệ tăng trưởng (%) từ tháng `t-1` sang tháng `t` (độ dài 5): `(dt[t] - dt[t-1]) / dt[t-1] * 100`, gán vào `ans`.",
            "dt <- c(100, 120, 114, 140, 168, 160)\nans <- numeric(0)",
            "dt <- c(100, 120, 114, 140, 168, 160)\nans <- diff(dt) / dt[-length(dt)] * 100",
            hint="Dùng `diff(dt) / dt[-length(dt)] * 100`.",
        ),
        num_prob(
            "R013", "Tích lũy doanh thu và tìm tháng vượt mốc", TOPIC, "medium",
            "Cho doanh thu 12 tháng `dt <- c(45, 52, 60, 48, 70, 85, 90, 75, 80, 95, 110, 120)`. Dùng `cumsum()` tìm tháng đầu tiên mà tổng doanh thu lũy kế đạt ít nhất `400`. Gán chỉ số tháng (số nguyên) vào `ans`.",
            "dt <- c(45, 52, 60, 48, 70, 85, 90, 75, 80, 95, 110, 120)\nans <- 0",
            "dt <- c(45, 52, 60, 48, 70, 85, 90, 75, 80, 95, 110, 120)\nans <- which(cumsum(dt) >= 400)[1]",
            hint="Kết hợp `cumsum(dt)` với `which(...)[1]`.",
        ),
        num_prob(
            "R014", "Tìm vị trí và giá trị lớn thứ hai", TOPIC, "medium",
            "Cho `x <- c(14, 29, 8, 29, 21, 17, 25, 29)`. Hãy tìm giá trị lớn thứ hai phân biệt (strictly second largest) trong `x` và gán vào `ans`.",
            "x <- c(14, 29, 8, 29, 21, 17, 25, 29)\nans <- 0",
            "x <- c(14, 29, 8, 29, 21, 17, 25, 29)\nans <- sort(unique(x), decreasing = TRUE)[2]",
            hint="Loại giá trị trùng bằng `unique(x)` trước khi `sort(..., decreasing = TRUE)[2]`.",
        ),
        # --- Matrix Operations (R015 - R020) ---
        num_prob(
            "R015", "Tạo ma trận điền theo hàng và tính tổng từng dòng", TOPIC, "easy",
            "Tạo ma trận `m` kích thước `3 × 4` chứa các số từ `1` đến `12`, điền **theo hàng** (`byrow = TRUE`). Tính tổng từng dòng bằng `rowSums(m)` và gán vào `ans`.",
            "# Tạo ma trận 3x4 theo hàng\nans <- numeric(0)",
            "m <- matrix(1:12, nrow = 3, ncol = 4, byrow = TRUE)\nans <- rowSums(m)",
            hint="Nhớ đặt `byrow = TRUE` trong `matrix()`, vì mặc định R điền theo cột.",
        ),
        num_prob(
            "R016", "Tính trung bình từng cột của ma trận điểm", TOPIC, "easy",
            "Tạo ma trận điểm `m <- matrix(c(8,7,9,6, 7,8,8,7, 9,6,8,9), nrow = 4, ncol = 3)` (4 sinh viên × 3 môn). Gán vector trung bình từng môn (`colMeans`) vào `ans`.",
            "m <- matrix(c(8,7,9,6, 7,8,8,7, 9,6,8,9), nrow = 4, ncol = 3)\nans <- numeric(0)",
            "m <- matrix(c(8,7,9,6, 7,8,8,7, 9,6,8,9), nrow = 4, ncol = 3)\nans <- colMeans(m)",
            hint="Dùng hàm `colMeans(m)`.",
        ),
        num_prob(
            "R017", "Đường chéo chính và chuyển vị ma trận", TOPIC, "medium",
            "Cho ma trận vuông `m <- matrix(1:16, nrow = 4, byrow = TRUE)`. Tính ma trận `s <- m + t(m)` rồi lấy tổng các phần tử trên đường chéo chính của `s` gán vào `ans`.",
            "m <- matrix(1:16, nrow = 4, byrow = TRUE)\nans <- 0",
            "m <- matrix(1:16, nrow = 4, byrow = TRUE)\ns <- m + t(m)\nans <- sum(diag(s))",
            hint="Dùng `t(m)` để chuyển vị và `diag(s)` để trích đường chéo chính.",
        ),
        num_prob(
            "R018", "Nhân ma trận doanh số (Matrix Multiplication)", TOPIC, "medium",
            "Cho ma trận số lượng bán của 3 cửa hàng cho 2 sản phẩm `Q <- matrix(c(10, 5, 8, 12, 6, 4), nrow = 3, byrow = TRUE)` và vector đơn giá `P <- c(200, 350)`. Dùng phép nhân ma trận `%*%` tính tổng doanh thu của từng cửa hàng (vector độ dài 3), gán vào `ans`.",
            "Q <- matrix(c(10, 5, 8, 12, 6, 4), nrow = 3, byrow = TRUE)\nP <- c(200, 350)\nans <- numeric(0)",
            "Q <- matrix(c(10, 5, 8, 12, 6, 4), nrow = 3, byrow = TRUE)\nP <- c(200, 350)\nans <- as.numeric(Q %*% P)",
            hint="Dùng `as.numeric(Q %*% P)` để chuyển ma trận 3×1 thành vector số.",
        ),
        num_prob(
            "R019", "Chuẩn hóa từng cột ma trận về Z-score", TOPIC, "medium",
            "Cho `m <- matrix(c(10, 20, 30, 40, 2, 4, 6, 8), nrow = 4)`. Dùng `scale(m)` để chuẩn hóa từng cột về trung bình 0, độ lệch chuẩn 1. Gán dòng cuối cùng của ma trận sau chuẩn hóa (vector độ dài 2) vào `ans`.",
            "m <- matrix(c(10, 20, 30, 40, 2, 4, 6, 8), nrow = 4)\nans <- numeric(0)",
            "m <- matrix(c(10, 20, 30, 40, 2, 4, 6, 8), nrow = 4)\nz <- scale(m)\nans <- as.numeric(z[nrow(z), ])",
            hint="Hàm `scale(m)` chuẩn hóa từng cột của ma trận.",
        ),
        num_prob(
            "R020", "Tìm phần tử lớn nhất theo từng hàng ma trận", TOPIC, "medium",
            "Cho `m <- matrix(c(3, 9, 4, 12, 5, 8, 15, 2, 7, 6, 11, 1), nrow = 3, byrow = TRUE)`. Dùng `apply(m, 1, max)` tìm giá trị lớn nhất của mỗi hàng và gán vào `ans`.",
            "m <- matrix(c(3, 9, 4, 12, 5, 8, 15, 2, 7, 6, 11, 1), nrow = 3, byrow = TRUE)\nans <- numeric(0)",
            "m <- matrix(c(3, 9, 4, 12, 5, 8, 15, 2, 7, 6, 11, 1), nrow = 3, byrow = TRUE)\nans <- apply(m, 1, max)",
            hint="`MARGIN = 1` trong `apply()` duyệt theo từng hàng, `MARGIN = 2` theo từng cột.",
        ),
        # --- Factor & List (R021 - R028) ---
        num_prob(
            "R021", "Factor có thứ tự (Ordered Factor) và đếm điều kiện", TOPIC, "easy",
            "Cho `xep_loai <- c('Trung binh', 'Gioi', 'Kha', 'Xuat sac', 'Yeu', 'Kha', 'Gioi')`. Tạo ordered factor theo thứ tự tăng dần `c('Yeu', 'Trung binh', 'Kha', 'Gioi', 'Xuat sac')`. Đếm số quan sát từ `'Kha'` trở lên (`>= 'Kha'`) và gán vào `ans`.",
            "xep_loai <- c('Trung binh', 'Gioi', 'Kha', 'Xuat sac', 'Yeu', 'Kha', 'Gioi')\nans <- 0",
            "xep_loai <- c('Trung binh', 'Gioi', 'Kha', 'Xuat sac', 'Yeu', 'Kha', 'Gioi')\nf <- factor(xep_loai, levels = c('Yeu', 'Trung binh', 'Kha', 'Gioi', 'Xuat sac'), ordered = TRUE)\nans <- sum(f >= 'Kha')",
            hint="Đặt `ordered = TRUE` trong `factor()` mới có thể so sánh `>=`.",
        ),
        num_prob(
            "R022", "Tránh bẫy chuyển factor số sang numeric", TOPIC, "easy",
            "Cho `f <- factor(c('10', '20', '30', '10', '40'))`. Hãy tính tổng giá trị số **thật** của các phần tử trong `f` (phải ra `110`, không phải tổng chỉ số level!) và gán vào `ans`.",
            "f <- factor(c('10', '20', '30', '10', '40'))\nans <- 0",
            "f <- factor(c('10', '20', '30', '10', '40'))\nans <- sum(as.numeric(as.character(f)))",
            hint="Bẫy kinh điển: `as.numeric(f)` trả về mã level `1,2,3...`. Phải dùng `as.numeric(as.character(f))`!",
        ),
        num_prob(
            "R023", "Truy cập phần tử List bằng `[[]]` và `$`", TOPIC, "easy",
            "Cho danh sách thông tin sinh viên:\n```r\nsv <- list(ten = 'An', diem = c(8.0, 9.0, 8.5), tin_chi = c(3, 3, 2))\n```\nTính điểm trung bình các môn trong `sv$diem` cộng thêm tổng số tín chỉ trong `sv[['tin_chi']]`, gán vào `ans`.",
            "sv <- list(ten = 'An', diem = c(8.0, 9.0, 8.5), tin_chi = c(3, 3, 2))\nans <- 0",
            "sv <- list(ten = 'An', diem = c(8.0, 9.0, 8.5), tin_chi = c(3, 3, 2))\nans <- mean(sv$diem) + sum(sv[['tin_chi']])",
            hint="Dùng `sv[['diem']]` hoặc `sv$diem` để lấy vector bên trong (không dùng `sv['diem']` vì nó trả về list con).",
        ),
        custom_prob(
            "R024", "Thêm, sửa và xóa phần tử trong List", TOPIC, "easy",
            "Cho `sv <- list(ten = 'Binh', tuoi = 20, diem = 7.5, ghi_chu = 'tam')`.\nHãy thực hiện trên `sv`:\n1. Thêm phần tử `lop = 'DS01'`.\n2. Cập nhật `diem` thành `8.2`.\n3. Xóa phần tử `ghi_chu` bằng cách gán `NULL`.",
            "sv <- list(ten = 'Binh', tuoi = 20, diem = 7.5, ghi_chu = 'tam')\n# Chỉnh sửa list sv\n",
            "sv <- list(ten = 'Binh', tuoi = 20, diem = 7.5, ghi_chu = 'tam')\nsv$lop <- 'DS01'\nsv$diem <- 8.2\nsv$ghi_chu <- NULL",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("sv", envir = user_env, inherits = FALSE)) return(list(passed = FALSE, message = "Không tìm thấy list `sv`."))
  sv <- get("sv", envir = user_env)
  if (!is.list(sv)) return(list(passed = FALSE, message = "`sv` phải là list."))
  if (!identical(sv$lop, "DS01")) return(list(passed = FALSE, message = "Thiếu hoặc sai `sv$lop` (cần 'DS01')."))
  if (!isTRUE(all.equal(sv$diem, 8.2))) return(list(passed = FALSE, message = "`sv$diem` cần được cập nhật thành 8.2."))
  if ("ghi_chu" %in% names(sv)) return(list(passed = FALSE, message = "Chưa xóa phần tử `ghi_chu` (gán NULL)."))
  list(passed = TRUE, message = "Chính xác! List `sv` đã được cập nhật đầy đủ.")
}
""",
            hint="Gán `sv$ghi_chu <- NULL` để xóa hẳn phần tử khỏi list.",
        ),
        num_prob(
            "R025", "Trích xuất dữ liệu từ List lồng nhau (Nested List)", TOPIC, "medium",
            "Cho `lop <- list(nhom1 = list(diem = c(7, 8, 9)), nhom2 = list(diem = c(6, 7, 8)), nhom3 = list(diem = c(9, 9, 10)))`. Tính điểm trung bình của từng nhóm (vector số có tên `nhom1`, `nhom2`, `nhom3`) và gán vào `ans`.",
            "lop <- list(nhom1 = list(diem = c(7, 8, 9)), nhom2 = list(diem = c(6, 7, 8)), nhom3 = list(diem = c(9, 9, 10)))\nans <- numeric(0)",
            "lop <- list(nhom1 = list(diem = c(7, 8, 9)), nhom2 = list(diem = c(6, 7, 8)), nhom3 = list(diem = c(9, 9, 10)))\nans <- vapply(lop, function(x) mean(x$diem), numeric(1))",
            check_names=True,
            hint="Dùng `sapply(lop, \\(x) mean(x$diem))` hoặc `vapply(lop, \\(x) mean(x$diem), numeric(1))`.",
        ),
        df_prob(
            "R026", "Tạo và lọc Data Frame cơ bản (Base R)", TOPIC, "easy",
            "Tạo bảng `bang_diem` gồm 5 sinh viên: `ten = c('An', 'Binh', 'Chi', 'Dung', 'Giang')`, `toan = c(8.5, 6.0, 9.0, 5.5, 7.5)`, `anh = c(7.5, 8.0, 8.5, 6.5, 8.0)`. Thêm cột `tb = (toan + anh) / 2`, rồi lọc các sinh viên có `tb >= 8.0`. Gán vào `ans`.",
            "# Tạo data.frame, thêm cột tb và lọc tb >= 8.0\nans <- NULL",
            "bang_diem <- data.frame(ten = c('An', 'Binh', 'Chi', 'Dung', 'Giang'), toan = c(8.5, 6.0, 9.0, 5.5, 7.5), anh = c(7.5, 8.0, 8.5, 6.5, 8.0))\nbang_diem$tb <- (bang_diem$toan + bang_diem$anh) / 2\nans <- bang_diem[bang_diem$tb >= 8.0, ]",
            hint="Dùng `bang_diem$tb <- ...` và lọc bằng `bang_diem[bang_diem$tb >= 8.0, ]`.",
        ),
        df_prob(
            "R027", "Sắp xếp Data Frame bằng order() trong Base R", TOPIC, "easy",
            "Từ bộ dữ liệu `mtcars`, lọc các xe có `cyl == 6`, chỉ giữ 3 cột `mpg`, `hp`, `wt`, và sắp xếp **giảm dần theo `mpg`** bằng base R (`order`). Gán vào `ans`.",
            "# Lọc cyl == 6, giữ mpg, hp, wt, sắp giảm dần theo mpg\nans <- NULL",
            "sub_df <- mtcars[mtcars$cyl == 6, c('mpg', 'hp', 'wt')]\nans <- sub_df[order(-sub_df$mpg), ]",
            hint="Dùng `order(-sub_df$mpg)` hoặc `order(sub_df$mpg, decreasing = TRUE)`.",
        ),
        num_prob(
            "R028", "Thống kê theo nhóm bằng tapply() / aggregate()", TOPIC, "medium",
            "Trên bộ dữ liệu `iris`, tính trung bình `Sepal.Length` cho từng loài (`Species`) bằng `tapply()`, làm tròn đến 4 chữ số thập phân (hoặc giữ nguyên). Gán vector có tên (`setosa`, `versicolor`, `virginica`) vào `ans`.",
            "# Dùng tapply() trên iris\nans <- numeric(0)",
            "ans <- tapply(iris$Sepal.Length, iris$Species, mean)",
            check_names=True,
            hint="`tapply(iris$Sepal.Length, iris$Species, mean)` trả về mảng 1 chiều có tên theo từng Species.",
        ),
        # --- Control Flow: if/ifelse/switch/for/while (R029 - R035) ---
        custom_prob(
            "R029", "Phân loại điểm bằng ifelse() lồng nhau", TOPIC, "easy",
            "Cho `diem <- c(9.2, 7.5, 4.8, 8.0, 6.4, 5.0)`. Dùng `ifelse()` tạo vector chuỗi `ans` phân loại:\n- `>= 8.0`: `'Gioi'`\n- `>= 6.5` và `< 8.0`: `'Kha'`\n- `>= 5.0` và `< 6.5`: `'Trung binh'`\n- `< 5.0`: `'Yeu'`",
            "diem <- c(9.2, 7.5, 4.8, 8.0, 6.4, 5.0)\nans <- character(0)",
            "diem <- c(9.2, 7.5, 4.8, 8.0, 6.4, 5.0)\nans <- ifelse(diem >= 8.0, 'Gioi', ifelse(diem >= 6.5, 'Kha', ifelse(diem >= 5.0, 'Trung binh', 'Yeu')))",
            """
check <- function(user_env, stdout, hidden_dir) {
  exp <- c("Gioi", "Kha", "Yeu", "Gioi", "Trung binh", "Trung binh")
  if (!exists("ans", envir = user_env, inherits = FALSE)) return(list(passed = FALSE, message = "Thiếu biến `ans`."))
  act <- get("ans", envir = user_env)
  if (!identical(as.character(act), exp)) {
    return(list(passed = FALSE, message = paste("Nhận:", paste(act, collapse=", "), "| Mong đợi:", paste(exp, collapse=", "))))
  }
  list(passed = TRUE, message = "Phân loại chính xác!")
}
""",
            hint="Chú ý thứ tự điều kiện từ cao xuống thấp trong `ifelse()`.",
        ),
        custom_prob(
            "R030", "Viết hàm tính phí vận chuyển bằng switch()", TOPIC, "easy",
            "Viết hàm `phi_ship(khu_vuc)` dùng `switch()` trả về phí vận chuyển:\n- `'noi_thanh'` → `20000`\n- `'ngoai_thanh'` → `35000`\n- `'tinh'` → `50000`\n- Giá trị khác (mặc định) → `NA_real_`",
            "phi_ship <- function(khu_vuc) {\n  # Dùng switch()\n}\n",
            "phi_ship <- function(khu_vuc) {\n  switch(khu_vuc, noi_thanh = 20000, ngoai_thanh = 35000, tinh = 50000, NA_real_)\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("phi_ship", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `phi_ship`."))
  f <- get("phi_ship", envir = user_env)
  if (f("noi_thanh") != 20000 || f("ngoai_thanh") != 35000 || f("tinh") != 50000)
    return(list(passed = FALSE, message = "Sai phí vận chuyển cho một trong các khu vực."))
  if (!is.na(f("nuoc_ngoai"))) return(list(passed = FALSE, message = "Khu vực không hợp lệ phải trả về NA."))
  list(passed = TRUE, message = "Hàm phi_ship() hoạt động chính xác!")
}
""",
            hint="Trong `switch(x, a = ..., b = ..., default)`, nhánh không đặt tên ở cuối là giá trị mặc định.",
        ),
        num_prob(
            "R031", "Mô phỏng lãi kép theo từng năm bằng vòng lặp for", TOPIC, "medium",
            "Một khoản tiết kiệm ban đầu `100` triệu đồng, lãi suất `7%/năm`, và cuối mỗi năm gửi thêm `20` triệu đồng. Dùng vòng lặp `for` tính số dư sau mỗi năm trong `10` năm (vector độ dài 10: năm 1 đến năm 10), gán vào `ans`.",
            "so_du <- numeric(10)\nvon <- 100\n# Viết vòng lặp for từ 1 đến 10\nans <- so_du",
            "so_du <- numeric(10)\nvon <- 100\nfor (i in seq_len(10)) {\n  von <- von * 1.07 + 20\n  so_du[i] <- von\n}\nans <- so_du",
            hint="Cấp phát trước `so_du <- numeric(10)` và cập nhật `von <- von * 1.07 + 20` mỗi năm.",
        ),
        num_prob(
            "R032", "Tìm số năm đạt mục tiêu tài chính bằng vòng lặp while", TOPIC, "medium",
            "Với vốn ban đầu `100` triệu, lãi suất `8%/năm` (ghép lãi hàng năm, không gửi thêm). Dùng vòng lặp `while` tìm số năm tối thiểu để số tiền đạt ít nhất `250` triệu. Gán số năm vào `ans`.",
            "von <- 100\nnam <- 0\n# Dùng while\nans <- 0",
            "von <- 100\nnam <- 0\nwhile (von < 250) {\n  von <- von * 1.08\n  nam <- nam + 1L\n}\nans <- nam",
            hint="Lặp `while (von < 250)` và tăng `nam <- nam + 1` mỗi vòng.",
        ),
        num_prob(
            "R033", "Dãy Fibonacci với vòng lặp for", TOPIC, "easy",
            "Tạo vector `ans` chứa `15` số đầu tiên của dãy Fibonacci bắt đầu từ `1, 1, 2, 3, 5, ...`.",
            "ans <- numeric(15)\n# Khởi tạo ans[1], ans[2] và lặp từ 3 đến 15\n",
            "ans <- numeric(15)\nans[1] <- 1\nans[2] <- 1\nfor (i in 3:15) ans[i] <- ans[i - 1] + ans[i - 2]",
            hint="Cấp phát trước `ans <- numeric(15)` rồi tính `ans[i] <- ans[i-1] + ans[i-2]`.",
        ),
        num_prob(
            "R034", "Kiểm tra số nguyên tố và đếm trong đoạn [2, 100]", TOPIC, "medium",
            "Viết đoạn code tìm tất cả các số nguyên tố từ `2` đến `100`, rồi gán **tổng** của chúng vào `ans`.",
            "# Tìm tổng các số nguyên tố trong [2, 100]\nans <- 0",
            "is_prime <- function(n) {\n  if (n < 2) return(FALSE)\n  if (n == 2) return(TRUE)\n  all(n %% 2:floor(sqrt(n)) != 0)\n}\nprimes <- Filter(is_prime, 2:100)\nans <- sum(primes)",
            hint="Một số `n > 2` là nguyên tố nếu `all(n %% 2:floor(sqrt(n)) != 0)`.",
        ),
        num_prob(
            "R035", "Lọc các giá trị chia hết cho 3 hoặc 5 nhưng không chia hết cho 15", TOPIC, "easy",
            "Xét dãy số nguyên `x <- 1:100`. Tính tổng các số chia hết cho 3 **hoặc** chia hết cho 5, **nhưng không** chia hết cho cả 3 và 5 (tức không chia hết cho 15). Gán vào `ans`.",
            "x <- 1:100\nans <- 0",
            "x <- 1:100\nans <- sum(x[(x %% 3 == 0 | x %% 5 == 0) & (x %% 15 != 0)])",
            hint="Dùng toán tử logic vector `|` và `&` (không dùng `||`, `&&`).",
        ),
        # --- apply family, native pipe, mixed structures (R036 - R040) ---
        num_prob(
            "R036", "Dùng vapply() tính độ dài từng vector trong List", TOPIC, "easy",
            "Cho `ds <- list(a = 1:5, b = c(2, 4, 6), c = 10:20, d = numeric(0))`. Dùng `vapply()` trả về vector số nguyên có tên chứa độ dài mỗi phần tử, gán vào `ans`.",
            "ds <- list(a = 1:5, b = c(2, 4, 6), c = 10:20, d = numeric(0))\nans <- integer(0)",
            "ds <- list(a = 1:5, b = c(2, 4, 6), c = 10:20, d = numeric(0))\nans <- vapply(ds, length, integer(1))",
            check_names=True,
            hint="`vapply(ds, length, integer(1))` an toàn hơn `sapply()` vì ép kiểu đầu ra cố định.",
        ),
        num_prob(
            "R037", "Dùng lapply() và sapply() trên các cột số của iris", TOPIC, "medium",
            "Tính độ lệch chuẩn (`sd`) của 4 cột số đầu tiên trong `iris` (`iris[, 1:4]`) bằng `sapply()` hoặc `vapply()`. Gán vector có tên vào `ans`.",
            "# Tính sd của 4 cột số trong iris\nans <- numeric(0)",
            "ans <- vapply(iris[, 1:4], sd, numeric(1))",
            check_names=True,
            hint="Data frame là một list các cột, nên có thể áp dụng `vapply(iris[, 1:4], sd, numeric(1))` trực tiếp.",
        ),
        num_prob(
            "R038", "Chuỗi xử lý bằng Native Pipe |> của R 4.1+", TOPIC, "easy",
            "Cho `x <- c(-4, 9, NA, 16, -1, 25, 36)`. Dùng native pipe `|>` thực hiện lần lượt:\n1. Giữ các số dương không `NA` (`x[!is.na(x) & x > 0]`).\n2. Lấy căn bậc hai (`sqrt`).\n3. Tính trung bình (`mean`).\nGán vào `ans`.",
            "x <- c(-4, 9, NA, 16, -1, 25, 36)\nans <- 0",
            "x <- c(-4, 9, NA, 16, -1, 25, 36)\nans <- x[!is.na(x) & x > 0] |> sqrt() |> mean()",
            hint="Pipe `|>` đưa kết quả vế trái vào đối số đầu tiên của hàm vế phải.",
        ),
        num_prob(
            "R039", "Bảng tần số chéo (table) và tỷ lệ phần trăm", TOPIC, "medium",
            "Trên `mtcars`, lập bảng tần số giữa số xi-lanh (`cyl`) và hộp số (`am`, 0 = tự động, 1 = số sàn). Tính tỷ lệ (từ 0 đến 1) xe số sàn (`am == 1`) trong nhóm `cyl == 4`. Gán vào `ans`.",
            "# Tính tỷ lệ am == 1 trong nhóm cyl == 4 của mtcars\nans <- 0",
            "tab <- table(mtcars$cyl, mtcars$am)\nprop <- prop.table(tab, margin = 1)\nans <- as.numeric(prop['4', '1'])",
            hint="Dùng `prop.table(table(mtcars$cyl, mtcars$am), margin = 1)` để tính tỷ lệ theo từng dòng.",
        ),
        custom_prob(
            "R040", "Tổng hợp Base R: Viết hàm tóm tắt vector số", TOPIC, "hard",
            "Viết hàm `tom_tat_so(x)` nhận vào vector số `x` (có thể chứa `NA`), trả về một `list` gồm đúng 5 phần tử đặt tên:\n- `n_valid`: số phần tử không `NA`\n- `n_na`: số phần tử `NA`\n- `mean`: trung bình (bỏ `NA`)\n- `median`: trung vị (bỏ `NA`)\n- `sd`: độ lệch chuẩn (bỏ `NA`)",
            "tom_tat_so <- function(x) {\n  # Trả về list(n_valid=..., n_na=..., mean=..., median=..., sd=...)\n}\n",
            "tom_tat_so <- function(x) {\n  list(\n    n_valid = sum(!is.na(x)),\n    n_na = sum(is.na(x)),\n    mean = mean(x, na.rm = TRUE),\n    median = median(x, na.rm = TRUE),\n    sd = sd(x, na.rm = TRUE)\n  )\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("tom_tat_so", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `tom_tat_so`."))
  f <- get("tom_tat_so", envir = user_env)
  res <- f(c(10, 20, NA, 30, 40, NA))
  if (!is.list(res)) return(list(passed = FALSE, message = "Hàm phải trả về list."))
  req <- c("n_valid", "n_na", "mean", "median", "sd")
  if (!all(req %in% names(res))) return(list(passed = FALSE, message = "Thiếu một số tên phần tử trong list."))
  if (res$n_valid != 4 || res$n_na != 2) return(list(passed = FALSE, message = "Sai n_valid hoặc n_na."))
  if (abs(res$mean - 25) > 1e-4 || abs(res$median - 25) > 1e-4 || abs(res$sd - sd(c(10,20,30,40))) > 1e-4)
    return(list(passed = FALSE, message = "Sai giá trị mean/median/sd."))
  list(passed = TRUE, message = "Hàm tom_tat_so() hoàn hảo!")
}
""",
            hint="Nhớ dùng `na.rm = TRUE` cho `mean`, `median`, `sd` và `is.na(x)` để đếm NA.",
        ),
    ]

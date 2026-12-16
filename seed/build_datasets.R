# ==============================================================================
# Build all reproducible datasets for R-OJ 300 problems
# ==============================================================================
suppressPackageStartupMessages({
  library(tidyverse)
  library(jsonlite)
})

args <- commandArgs(trailingOnly = TRUE)
out_root <- if (length(args) >= 1) args[1] else "data/datasets"
dir.create(out_root, recursive = TRUE, showWarnings = FALSE)

mk <- function(sub) {
  p <- file.path(out_root, sub)
  dir.create(p, recursive = TRUE, showWarnings = FALSE)
  p
}

# 1. io_basic ------------------------------------------------------------------
d_io <- mk("io_basic")
dir.create(file.path(d_io, "thang"), showWarnings = FALSE)

sv <- tibble(
  mssv = c("SV001", "SV002", "SV003", "SV004", "SV005", "SV006", "SV007", "SV008"),
  ho_ten = c("Nguyen Van An", "Tran Thi Binh", "Le Minh Chi", "Pham Quoc Dung",
             "Hoang Gia Bao", "Vo Thi Hanh", "Dang Khanh Linh", "Bui Duc Minh"),
  khoa = c("CNTT", "KT", "CNTT", "QTKD", "CNTT", "KT", "QTKD", "CNTT"),
  diem_r = c(8.5, 7.2, 9.1, 6.4, 8.0, 7.8, 6.9, 9.4),
  diem_sql = c(7.8, 8.1, 8.9, 6.0, 8.5, 7.4, 7.1, 9.0),
  tin_chi = c(18L, 16L, 20L, 15L, 18L, 16L, 17L, 20L)
)
write_csv(sv, file.path(d_io, "sinhvien.csv"))
write_tsv(sv, file.path(d_io, "sinhvien.tsv"))
saveRDS(sv, file.path(d_io, "sinhvien.rds"))
write_json(sv, file.path(d_io, "sinhvien.json"), pretty = TRUE)

# European/Vietnamese semicolon CSV with comma decimal
vn_csv <- c(
  "chi_nhanh;thang;doanh_thu;ty_le_tang",
  "Quan 1;1;1250,5;0,12",
  "Quan 3;1;980,25;0,08",
  "Thu Duc;1;1540,75;0,15",
  "Quan 1;2;1310,0;0,05",
  "Quan 3;2;1020,5;0,04",
  "Thu Duc;2;1680,25;0,09"
)
writeLines(vn_csv, file.path(d_io, "doanhthu_vn.csv"))

# Pipe-delimited file without header
pipe_lines <- c(
  "SP01|Ao so mi|250000|40",
  "SP02|Quan tay|420000|25",
  "SP03|Giay da|890000|15",
  "SP04|Tui xach|650000|20",
  "SP05|Mu luoi trai|150000|60"
)
writeLines(pipe_lines, file.path(d_io, "sanpham_noheader.txt"))

# Report CSV with 3 metadata lines to skip
meta_lines <- c(
  "# Bao cao doanh so quy 1",
  "# Don vi: trieu VND",
  "# Ngay xuat: 2026-04-01",
  "ma_ch,khu_vuc,doanh_so,don_hang",
  "CH01,Nam,420.5,120",
  "CH02,Bac,380.0,105",
  "CH03,Trung,215.5,64",
  "CH04,Nam,510.0,150",
  "CH05,Bac,295.0,88"
)
writeLines(meta_lines, file.path(d_io, "baocao_skip.csv"))

# Disguised NA file
na_lines <- c(
  "ma_nv,phong,luong,thuong",
  "NV01,IT,25000,3000",
  "NV02,HR,N/A,1500",
  "NV03,Sales,18000,-",
  "NV04,IT,28000,4000",
  "NV05,HR,16000,",
  "NV06,Sales,khong ro,2000",
  "NV07,IT,31000,5000"
)
writeLines(na_lines, file.path(d_io, "nhanvien_na.csv"))

# Vietnamese formatted numbers text
vn_num_lines <- c(
  "ma_hd,khach_hang,so_tien,chiet_khau",
  "HD01,Cong ty A,\"1.250.000,50\",5%",
  "HD02,Cong ty B,\"2.500.000,00\",10%",
  "HD03,Cong ty C,\"875.250,25\",0%",
  "HD04,Cong ty D,\"4.100.000,75\",12%"
)
writeLines(vn_num_lines, file.path(d_io, "hoadon_vn.csv"))

# Nested JSON file
nested_json <- list(
  cong_ty = "UEH Analytics",
  nam = 2026,
  nhan_su = data.frame(
    ma = c("A1", "A2", "A3", "A4"),
    ten = c("An", "Binh", "Chi", "Dung"),
    phong = c("Data", "Data", "BI", "BI"),
    luong = c(22, 26, 20, 24),
    stringsAsFactors = FALSE
  )
)
write_json(nested_json, file.path(d_io, "congty.json"), auto_unbox = TRUE, pretty = TRUE)

# Multi-file monthly CSVs
for (m in 1:3) {
  set.seed(100 + m)
  df_m <- tibble(
    ngay = sprintf("2026-0%d-%02d", m, c(5, 12, 19, 25)),
    chi_nhanh = c("Q1", "Q3", "Thu Duc", "Q1"),
    san_pham = c("Ao", "Quan", "Giay", "Ao"),
    so_luong = c(10L, 6L, 4L, 12L) + m,
    don_gia = c(200, 350, 700, 200)
  )
  write_csv(df_m, file.path(d_io, "thang", sprintf("T0%d.csv", m)))
}

# 2. vn_commerce (cleaning, strings, dates, factors, dplyr) --------------------
d_com <- mk("vn_commerce")
don_hang <- tibble(
  ma_don = c("DH-001", "DH-002", "DH-003", "DH-004", "DH-005", "DH-006",
             "DH-007", "DH-008", "DH-009", "DH-010", "DH-011", "DH-012"),
  khach_hang = c("  nguyen van an ", "TRAN  THI BINH", "le minh chi", "  Pham Quoc  Dung",
                 "hoang gia bao", "VO THI HANH ", "dang khanh linh", "bui duc minh",
                 "nguyen van an", "tran thi binh ", "le minh chi", "pham quoc dung"),
  sdt = c("0901-234-567", "(091) 234 5678", "0987.654.321", "0909 111 222",
          "0912-888-999", "0933 444 555", "0977.222.333", "0901-234-567",
          "0901 234 567", "0912345678", "0987654321", "0909-111-222"),
  email = c("an.nv@ueh.edu.vn", "binh@gmail.com", "chi.lm@ueh.edu.vn", "dung@company.vn",
            "bao@gmail.com", "hanh.vt@ueh.edu.vn", "linh@yahoo.com", "minh@gmail.com",
            "an.nv@ueh.edu.vn", "binh@gmail.com", "chi.lm@ueh.edu.vn", "dung@company.vn"),
  ngay_dat = c("05/01/2026", "14/01/2026", "28/01/2026", "02/02/2026",
               "19/02/2026", "28/02/2026", "10/03/2026", "15/03/2026",
               "22/03/2026", "03/04/2026", "18/04/2026", "30/04/2026"),
  kenh = c("Web", "App", "web", "Cua hang", "APP", "Web",
           "Tiktok", "App", "Web", "Shopee", "Cua hang", NA),
  danh_gia = c("Rat hai long", "Hai long", "Binh thuong", "Khong hai long",
               "Hai long", "Rat hai long", NA, "Hai long",
               "Rat hai long", "Binh thuong", "Hai long", "Rat khong hai long"),
  doanh_thu = c(1200, 850, 2100, 450, NA, 1750, 920, 1600, 1400, 780, NA, 2300),
  chi_phi = c(700, 500, 1300, 300, 400, 1000, 600, 950, 820, 480, 550, 1400)
)
write_csv(don_hang, file.path(d_com, "don_hang.csv"))

# 3. vn_school (joins, pivot, relational tables) -------------------------------
d_sch <- mk("vn_school")
khoa <- tibble(
  ma_khoa = c("CNTT", "KT", "QTKD", "TCNH"),
  ten_khoa = c("Cong nghe Thong tin", "Kinh te", "Quan tri Kinh doanh", "Tai chinh Ngan hang"),
  toa_nha = c("B1", "A1", "B2", "A2")
)
sinh_vien <- tibble(
  mssv = c("SV01", "SV02", "SV03", "SV04", "SV05", "SV06"),
  ho_ten = c("An", "Binh", "Chi", "Dung", "Giang", "Hanh"),
  ma_khoa = c("CNTT", "CNTT", "KT", "QTKD", "CNTT", "LUAT"),
  nam_nhap_hoc = c(2023L, 2023L, 2024L, 2024L, 2025L, 2024L)
)
hoc_phan <- tibble(
  ma_hp = c("R101", "SQL101", "STAT201", "ML301"),
  ten_hp = c("Lap trinh R", "Co so du lieu", "Thong ke ung dung", "Hoc may"),
  tin_chi = c(3L, 3L, 3L, 4L)
)
dang_ky <- tibble(
  mssv = c("SV01", "SV01", "SV02", "SV02", "SV03", "SV04", "SV05", "SV09"),
  ma_hp = c("R101", "SQL101", "R101", "ML301", "STAT201", "R101", "R101", "R101"),
  diem = c(8.5, 7.8, 9.2, 8.0, 7.0, 6.2, 8.8, 5.5)
)
nhan_vien <- tibble(
  ma_nv = c("E01", "E02", "E03", "E04", "E05"),
  ten_nv = c("Minh", "Lan", "Tuan", "Hoa", "Nam"),
  ma_ql = c(NA, "E01", "E01", "E02", "E02"),
  luong = c(45, 30, 28, 18, 20)
)
xep_loai_thang <- tibble(
  diem_san = c(0.0, 5.0, 6.5, 8.0, 9.0),
  diem_chu = c("F", "C", "B", "A", "A+")
)
write_csv(khoa, file.path(d_sch, "khoa.csv"))
write_csv(sinh_vien, file.path(d_sch, "sinh_vien.csv"))
write_csv(hoc_phan, file.path(d_sch, "hoc_phan.csv"))
write_csv(dang_ky, file.path(d_sch, "dang_ky.csv"))
write_csv(nhan_vien, file.path(d_sch, "nhan_vien.csv"))
write_csv(xep_loai_thang, file.path(d_sch, "xep_loai_thang.csv"))

# 4. vn_sales (purrr batch files including 1 corrupt file) ---------------------
d_sal <- mk("vn_sales")
for (m in 1:4) {
  set.seed(200 + m)
  df <- tibble(
    ngay = sprintf("2026-0%d-%02d", m, c(3, 10, 17, 24, 28)),
    chi_nhanh = c("Q1", "Q3", "Thu Duc", "Q1", "Q3"),
    san_pham = c("Ao", "Quan", "Giay", "Ao", "Giay"),
    so_luong = c(5L, 3L, 2L, 8L, 4L) + m,
    don_gia = c(200, 350, 700, 200, 700)
  )
  write_csv(df, file.path(d_sal, sprintf("ban_hang_0%d.csv", m)))
}
# Corrupt file missing don_gia column
write_csv(tibble(ngay = "2026-05-01", chi_nhanh = "Q1", san_pham = "Ao", so_luong = 2L),
          file.path(d_sal, "ban_hang_05_loi.csv"))

# 5. ML Datasets (6 realistic tasks with hidden test_labels.csv) ---------------
make_ml_dir <- function(name) {
  d <- mk(name)
  dir.create(file.path(d, "hidden"), showWarnings = FALSE)
  d
}

# ML 1: can_ho (Regression — HCMC apartment prices, inspired by Bài 8)
set.seed(42)
n_ch <- 500
quan_levels <- c("Q1", "Q2", "Q7", "BinhThanh", "ThuDuc")
quan_eff <- c(Q1 = 2.2, Q2 = 1.4, Q7 = 0.8, BinhThanh = 0.6, ThuDuc = 0.0)
quan <- sample(quan_levels, n_ch, replace = TRUE)
dien_tich <- round(runif(n_ch, 40, 120), 1)
so_phong <- pmax(1L, pmin(4L, round(dien_tich / 32) + sample(-1:1, n_ch, replace = TRUE, prob = c(0.15, 0.7, 0.15))))
tuoi_nha <- sample(0:20, n_ch, replace = TRUE)
tang <- sample(1:25, n_ch, replace = TRUE)
so_hong <- sample(c(0L, 1L), n_ch, replace = TRUE, prob = c(0.25, 0.75))
gia_ty <- round(
  0.8 + 0.055 * dien_tich + 0.35 * so_phong - 0.06 * tuoi_nha + 0.02 * tang +
    0.55 * so_hong + quan_eff[quan] + rnorm(n_ch, 0, 0.32),
  2
)
ch_df <- tibble(
  ma_tin = sprintf("CH%04d", 1:n_ch),
  quan = quan, dien_tich = dien_tich, so_phong = so_phong,
  tuoi_nha = tuoi_nha, tang = tang, so_hong = so_hong, gia_ty = gia_ty
)
d_ch <- make_ml_dir("ml_can_ho")
write_csv(ch_df[1:380, ], file.path(d_ch, "train.csv"))
write_csv(ch_df[381:500, ] |> select(-gia_ty), file.path(d_ch, "test_features.csv"))
write_csv(ch_df[381:500, ] |> select(gia_ty), file.path(d_ch, "hidden", "test_labels.csv"))

# ML 2: can_ho_na (Regression with missing values — anti-leakage imputation)
ch_na <- ch_df
set.seed(43)
ch_na$tuoi_nha[sample(1:380, 35)] <- NA
ch_na$dien_tich[sample(1:380, 20)] <- NA
ch_na$tuoi_nha[sample(381:500, 15)] <- NA
ch_na$dien_tich[sample(381:500, 10)] <- NA
d_chna <- make_ml_dir("ml_can_ho_na")
write_csv(ch_na[1:380, ], file.path(d_chna, "train.csv"))
write_csv(ch_na[381:500, ] |> select(-gia_ty), file.path(d_chna, "test_features.csv"))
write_csv(ch_na[381:500, ] |> select(gia_ty), file.path(d_chna, "hidden", "test_labels.csv"))

# ML 3: tin_dung (Binary Classification — good vs bad credit)
set.seed(101)
n_td <- 600
thu_nhap <- round(rlnorm(n_td, log(18), 0.45), 1)
no_hien_tai <- round(runif(n_td, 0, 60), 1)
tuoi_td <- sample(21:60, n_td, replace = TRUE)
lich_su_tre <- rpois(n_td, 0.8)
tham_nien <- pmax(0, round(tuoi_td - 21 - runif(n_td, 0, 8), 1))
lin_pred <- -1.8 + 0.08 * no_hien_tai - 0.14 * thu_nhap + 1.35 * lich_su_tre - 0.05 * tham_nien
prob_bad <- 1 / (1 + exp(-lin_pred))
status <- ifelse(runif(n_td) < prob_bad, "bad", "good")
td_df <- tibble(
  thu_nhap = thu_nhap, no_hien_tai = no_hien_tai, tuoi = tuoi_td,
  lich_su_tre = lich_su_tre, tham_nien = tham_nien, status = status
)
d_td <- make_ml_dir("ml_tin_dung")
write_csv(td_df[1:450, ], file.path(d_td, "train.csv"))
write_csv(td_df[451:600, ] |> select(-status), file.path(d_td, "test_features.csv"))
write_csv(td_df[451:600, ] |> select(status), file.path(d_td, "hidden", "test_labels.csv"))

# ML 4: luong_it (Non-linear Regression — log/quadratic experience)
set.seed(202)
n_lg <- 450
kinh_nghiem <- round(runif(n_lg, 0.5, 15), 1)
cap_bac <- ifelse(kinh_nghiem < 3, "Junior", ifelse(kinh_nghiem < 7, "Mid", "Senior"))
ngon_ngu <- sample(c("R", "Python", "SQL"), n_lg, replace = TRUE)
ngoai_ngu <- sample(c(0L, 1L), n_lg, replace = TRUE)
luong <- round(10 + 3.2 * kinh_nghiem - 0.11 * kinh_nghiem^2 +
                 ifelse(ngon_ngu == "Python", 2.5, ifelse(ngon_ngu == "R", 2.0, 0)) +
                 3.0 * ngoai_ngu + rnorm(n_lg, 0, 1.4), 2)
lg_df <- tibble(kinh_nghiem = kinh_nghiem, cap_bac = cap_bac, ngon_ngu = ngon_ngu, ngoai_ngu = ngoai_ngu, luong = luong)
d_lg <- make_ml_dir("ml_luong")
write_csv(lg_df[1:340, ], file.path(d_lg, "train.csv"))
write_csv(lg_df[341:450, ] |> select(-luong), file.path(d_lg, "test_features.csv"))
write_csv(lg_df[341:450, ] |> select(luong), file.path(d_lg, "hidden", "test_labels.csv"))

# ML 5: roi_bo (Churn Classification — imbalanced with tree/logistic signal)
set.seed(303)
n_rb <- 550
so_thang <- sample(1:48, n_rb, replace = TRUE)
phi_hang_thang <- round(runif(n_rb, 100, 900), 1)
so_lan_khieu_nai <- rpois(n_rb, 1.1)
hop_dong <- sample(c("thang", "mot_nam", "hai_nam"), n_rb, replace = TRUE, prob = c(0.5, 0.3, 0.2))
logit_rb <- -1.2 - 0.08 * so_thang + 0.003 * phi_hang_thang + 1.2 * so_lan_khieu_nai +
  ifelse(hop_dong == "thang", 1.1, ifelse(hop_dong == "mot_nam", -0.4, -1.5))
p_rb <- 1 / (1 + exp(-logit_rb))
roi_bo <- ifelse(runif(n_rb) < p_rb, "yes", "no")
rb_df <- tibble(so_thang = so_thang, phi_hang_thang = phi_hang_thang,
                so_lan_khieu_nai = so_lan_khieu_nai, hop_dong = hop_dong, roi_bo = roi_bo)
d_rb <- make_ml_dir("ml_roi_bo")
write_csv(rb_df[1:420, ], file.path(d_rb, "train.csv"))
write_csv(rb_df[421:550, ] |> select(-roi_bo), file.path(d_rb, "test_features.csv"))
write_csv(rb_df[421:550, ] |> select(roi_bo), file.path(d_rb, "hidden", "test_labels.csv"))

# ML 6: phan_loai_hoa (Multi-class classification on synthetic 3-species dataset)
set.seed(404)
n_fl <- 450
loai <- rep(c("A", "B", "C"), each = 150)
x1 <- c(rnorm(150, 2.0, 0.5), rnorm(150, 4.5, 0.6), rnorm(150, 6.8, 0.6))
x2 <- c(rnorm(150, 3.5, 0.4), rnorm(150, 2.5, 0.5), rnorm(150, 4.2, 0.5))
x3 <- c(rnorm(150, 1.2, 0.3), rnorm(150, 3.8, 0.5), rnorm(150, 5.5, 0.5))
fl_df <- tibble(x1 = round(x1, 2), x2 = round(x2, 2), x3 = round(x3, 2), loai = loai)
fl_df <- fl_df[sample(nrow(fl_df)), ]
d_fl <- make_ml_dir("ml_phan_loai_3lop")
write_csv(fl_df[1:330, ], file.path(d_fl, "train.csv"))
write_csv(fl_df[331:450, ] |> select(-loai), file.path(d_fl, "test_features.csv"))
write_csv(fl_df[331:450, ] |> select(loai), file.path(d_fl, "hidden", "test_labels.csv"))

cat("Built all datasets successfully in:", out_root, "\n")

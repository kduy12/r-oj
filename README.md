# R-OJ — Online Judge Luyện Lập Trình R (webR WebAssembly Edition)

Hệ thống Online Judge tối giản, thực dụng để học và luyện lập trình **R** hằng ngày:
- **Chạy & chấm code R 100% trực tiếp trên trình duyệt bằng webR (WebAssembly)** — không cần cài R trên server, không lo bảo mật RCE, deploy **0 đồng** trên Render Free!
- **Backend Flask siêu nhẹ** phục vụ UI, Auth (Flask-Login), danh sách **300 bài tập R**, bundle dataset/checker và lưu lịch sử `Submissions` + `Progress`.
- **Database linh hoạt**: dùng **SQLite** khi chạy local, tự động chuyển sang **PostgreSQL miễn phí (Neon / Supabase)** qua biến môi trường `DATABASE_URL` khi deploy lên Render Free.

## Tính năng chính
- **300 bài tập R thực hành** bám sát 8 chuyên đề học phần *Lập trình nâng cao với R* (R cơ bản, Nạp/xuất dữ liệu, `dplyr`, Làm sạch dữ liệu, Pivot & Joins, `ggplot2`, Lập trình hàm & `purrr`, Thống kê & Học máy).
- **6 chế độ chấm bài chuyên biệt cho R** chạy ngay trong webR ([graders.R](app/static/r/graders.R)):
  1. `exact_output` — So khớp `stdout`.
  2. `numeric_tolerance` — So số/vector số trong ngưỡng sai số `epsilon`.
  3. `dataframe` — So bảng (số dòng, số cột, tên cột, kiểu dữ liệu, giá trị + phản hồi chi tiết từng dòng/cột).
  4. `ggplot` — Kiểm tra cấu trúc đối tượng `ggplot2` (geoms, mappings, facets, scales, labs, themes) **không so pixel** và vẽ trực tiếp lên `<canvas>` của trình duyệt!
  5. `ml_metrics` — Chấm mô hình ML (RMSE, MAE, R², Accuracy, Precision, Recall, F1; tương thích cả vector `predict()` lẫn `.pred`/`.pred_class`).
  6. `custom_checker` — Kiểm thử hàm người học với nhiều bộ test case ẩn.
- **Tối ưu tốc độ webR**: Chạy trong Web Worker (`ChannelType.PostMessage`, không xung đột CDN Monaco), tải package R theo nhu cầu (on-demand) từ `repo.r-wasm.org` kèm shim nhẹ cho `library(tidyverse)`.

---

## 1. Chạy Local (Chỉ cần Python — Không cần cài R!)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

Copy-Item .env.example .env
python seed/seed_db.py
python run.py
```

Truy cập **http://127.0.0.1:5000** và đăng nhập mặc định:
- Username: `admin` / Password: `admin123` (đổi trong `.env` khi deploy)
- Mã mời tự đăng ký mặc định: `HOC-R-2026`

---

## 2. Deploy 0 đồng lên Render Free + Neon/Supabase PostgreSQL

1. Tạo một PostgreSQL database miễn phí trên **Neon** (https://neon.tech) hoặc **Supabase** (https://supabase.com) và copy chuỗi kết nối `postgresql://...`.
2. Đẩy mã nguồn lên GitHub.
3. Trên **Render** (https://render.com), chọn **New → Blueprint** (tự đọc `render.yaml`) hoặc **New → Web Service** (Python runtime, Plan: **Free**):
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `python seed/seed_db.py && gunicorn --workers 2 --threads 4 --bind 0.0.0.0:$PORT "app:create_app()"`
4. Thêm các biến môi trường:
   - `SECRET_KEY`: chuỗi ngẫu nhiên dài
   - `DATABASE_URL`: chuỗi `postgresql://...` từ Neon/Supabase
   - `ADMIN_USERNAME` / `ADMIN_PASSWORD` / `INVITE_CODE`

Lần khởi động đầu tiên, `seed/seed_db.py` tự tạo 3 bảng và nạp đủ 300 bài tập vào PostgreSQL mà không làm mất dữ liệu khi redeploy.

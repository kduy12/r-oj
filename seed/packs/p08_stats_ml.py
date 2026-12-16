"""Topic 08: Thống Kê & Học Máy với R (35 problems: R266 - R300)."""
from seed.packs import custom_prob, df_prob, ml_prob, num_prob

TOPIC = "08. Thống Kê & Học Máy"


def build_problems() -> list[dict]:
    return [
        # --- Part 1: Descriptive & Inferential Statistics (R266 - R280) ---
        num_prob(
            "R266", "Tính các tứ phân vị (Quantiles) và khoảng tứ phân vị IQR", TOPIC, "easy",
            "Trên `diamonds$price`, tính vector độ dài 4 gồm `c(Q1, Median, Q3, IQR)` (ứng với phân vị 25%, 50%, 75% và `IQR(diamonds$price)`). Gán vào `ans`.",
            "library(ggplot2)\nans <- numeric(0)",
            "library(ggplot2)\nq <- unname(quantile(diamonds$price, probs = c(0.25, 0.5, 0.75)))\nans <- c(q, IQR(diamonds$price))",
            hint="Dùng `quantile(diamonds$price, c(0.25, 0.5, 0.75))` và `IQR()`.",
        ),
        num_prob(
            "R267", "Hệ số tương quan Pearson và Spearman", TOPIC, "easy",
            "Trên `mtcars`, tính hệ số tương quan giữa `wt` và `mpg` theo 2 phương pháp `pearson` và `spearman`. Gán vector độ dài 2 `c(cor_pearson, cor_spearman)` vào `ans`.",
            "ans <- c(0, 0)",
            'ans <- c(cor(mtcars$wt, mtcars$mpg, method = "pearson"), cor(mtcars$wt, mtcars$mpg, method = "spearman"))',
            hint="Dùng `cor(x, y, method = 'pearson')` và `method = 'spearman'`.",
        ),
        num_prob(
            "R268", "Tính ma trận tương quan có xử lý NA (pairwise.complete.obs)", TOPIC, "easy",
            "Trên `airquality`, tính hệ số tương quan Pearson giữa `Ozone` và `Temp` với `use = 'complete.obs'` (bỏ các cặp thiếu dữ liệu). Gán vào `ans`.",
            "ans <- 0",
            'ans <- cor(airquality$Ozone, airquality$Temp, use = "complete.obs")',
            hint="Nếu không có `use = 'complete.obs'`, hàm `cor()` trả về `NA` khi cột chứa `NA`.",
        ),
        num_prob(
            "R269", "Kiểm định t độc lập hai mẫu (Welch Two Sample t-test)", TOPIC, "easy",
            "Trên `mtcars`, thực hiện kiểm định `t.test(mpg ~ am, data = mtcars)` so sánh mức tiêu hao nhiên liệu giữa xe số tự động (`am = 0`) và số sàn (`am = 1`). Trích ra vector độ dài 2 gồm `c(statistic, p.value)` và gán vào `ans`.",
            "ans <- c(0, 0)",
            "tt <- t.test(mpg ~ am, data = mtcars)\nans <- c(unname(tt$statistic), tt$p.value)",
            hint="Truy cập `tt$statistic` và `tt$p.value` từ đối tượng trả về bởi `t.test()`.",
        ),
        num_prob(
            "R270", "Khoảng tin cậy 95% cho trung bình mẫu", TOPIC, "easy",
            "Trên `iris$Sepal.Length` của riêng loài `'setosa'`, dùng `t.test(...)` trích khoảng tin cậy 95% (`conf.int`, vector độ dài 2 gồm cận dưới và cận trên). Gán vào `ans`.",
            "ans <- c(0, 0)",
            'x <- iris$Sepal.Length[iris$Species == "setosa"]\nans <- as.numeric(t.test(x, conf.level = 0.95)$conf.int)',
            hint="Truy cập `$conf.int` từ `t.test(x)`.",
        ),
        num_prob(
            "R271", "Kiểm định phi tham số Wilcoxon Rank-Sum (Mann-Whitney)", TOPIC, "medium",
            "Trên `ToothGrowth`, dùng `wilcox.test(len ~ supp, data = ToothGrowth, exact = FALSE)` kiểm định sự khác biệt độ dài răng giữa 2 phương pháp bổ sung (`OJ` vs `VC`). Gán `p.value` vào `ans`.",
            "ans <- 0",
            "wt <- wilcox.test(len ~ supp, data = ToothGrowth, exact = FALSE)\nans <- wt$p.value",
            hint="Đặt `exact = FALSE` khi có giá trị hòa (ties) để tránh cảnh báo.",
        ),
        num_prob(
            "R272", "Kiểm định Chi-bình phương tính độc lập (Chi-squared Test)", TOPIC, "medium",
            "Trên `mtcars`, lập bảng chéo `table(mtcars$cyl, mtcars$am)` và thực hiện `chisq.test(..., correct = FALSE)`. Trích vector độ dài 2 `c(statistic, p.value)` gán vào `ans`.",
            "ans <- c(0, 0)",
            "ct <- suppressWarnings(chisq.test(table(mtcars$cyl, mtcars$am), correct = FALSE))\nans <- c(unname(ct$statistic), ct$p.value)",
            hint="Dùng `chisq.test(table(mtcars$cyl, mtcars$am), correct = FALSE)`.",
        ),
        num_prob(
            "R273", "Phân tích phương sai một yếu tố (One-way ANOVA)", TOPIC, "medium",
            "Trên `iris`, chạy phân tích ANOVA `aov(Sepal.Length ~ Species, data = iris)` kiểm định sự khác biệt trung bình `Sepal.Length` giữa 3 loài hoa. Trích ra giá trị thống kê **F** (`summary(fit)[[1]][['F value']][1]`) và gán vào `ans`.",
            "ans <- 0",
            'fit <- aov(Sepal.Length ~ Species, data = iris)\nans <- summary(fit)[[1]][["F value"]][1]',
            hint="`summary(aov(...))[[1]]` là bảng ANOVA chứa các cột `Df`, `Sum Sq`, `Mean Sq`, `F value`, `Pr(>F)`.",
        ),
        num_prob(
            "R274", "Tính xác suất và phân vị phân phối Chuẩn (pnorm, qnorm)", TOPIC, "easy",
            "Giả sử điểm thi tuân theo phân phối chuẩn $X \\sim N(\\mu = 7.0, \\sigma = 1.2)$. Tính vector độ dài 2 `ans <- c(p_gioi, diem_top10)` trong đó:\n- `p_gioi`: xác suất $P(X \\ge 8.5)$\n- `diem_top10`: ngưỡng điểm phân vị 90% ($P(X \\le c) = 0.90$)",
            "ans <- c(0, 0)",
            "p_gioi <- 1 - pnorm(8.5, mean = 7.0, sd = 1.2)\ndiem_top10 <- qnorm(0.90, mean = 7.0, sd = 1.2)\nans <- c(p_gioi, diem_top10)",
            hint="Dùng `pnorm(8.5, 7, 1.2, lower.tail = FALSE)` và `qnorm(0.90, 7, 1.2)`.",
        ),
        num_prob(
            "R275", "Xác suất phân phối Nhị thức (Binomial: dbinom & pbinom)", TOPIC, "easy",
            "Một chiến dịch email có tỷ lệ phản hồi `p = 0.15`, gửi tới `n = 20` khách hàng độc lập. Tính vector độ dài 2:\n1. Xác suất có **đúng 3** khách phản hồi (`dbinom`)\n2. Xác suất có **ít nhất 5** khách phản hồi (`1 - pbinom(4, ...)`)\nGán vào `ans`.",
            "ans <- c(0, 0)",
            "ans <- c(dbinom(3, size = 20, prob = 0.15), 1 - pbinom(4, size = 20, prob = 0.15))",
            hint="Chú ý $P(X \\ge 5) = 1 - P(X \\le 4) = 1 - \\text{pbinom}(4, 20, 0.15)$.",
        ),
        num_prob(
            "R276", "Mô hình hồi quy tuyến tính đơn giản và R-squared", TOPIC, "easy",
            "Trên `mtcars`, ước lượng mô hình `fit <- lm(mpg ~ wt, data = mtcars)`. Trích ra vector độ dài 3: `c(intercept, slope_wt, r_squared)` và gán vào `ans`.",
            "ans <- c(0, 0, 0)",
            'fit <- lm(mpg ~ wt, data = mtcars)\nans <- c(unname(coef(fit)[1]), unname(coef(fit)["wt"]), summary(fit)$r.squared)',
            hint="Dùng `coef(fit)` cho hệ số chặn/góc và `summary(fit)$r.squared` cho $R^2$.",
        ),
        num_prob(
            "R277", "Hồi quy tuyến tính bội & Dự đoán giá trị mới", TOPIC, "easy",
            "Trên `mtcars`, khớp mô hình `fit <- lm(mpg ~ wt + hp + factor(cyl), data = mtcars)`. Dự đoán `mpg` cho một xe mới có `wt = 3.0`, `hp = 140`, `cyl = 6`. Gán giá trị dự đoán (1 số) vào `ans`.",
            "ans <- 0",
            "fit <- lm(mpg ~ wt + hp + factor(cyl), data = mtcars)\nnew_car <- data.frame(wt = 3.0, hp = 140, cyl = 6)\nans <- unname(predict(fit, newdata = new_car))",
            hint="Truyền `newdata = data.frame(wt = 3.0, hp = 140, cyl = 6)` vào `predict(fit, newdata = ...)`.",
        ),
        num_prob(
            "R278", "Tính RMSE và MAE thủ công từ phần dư của mô hình lm()", TOPIC, "easy",
            "Trên `mtcars`, khớp `fit <- lm(mpg ~ wt + hp, data = mtcars)`. Tính `RMSE = sqrt(mean(residuals(fit)^2))` và `MAE = mean(abs(residuals(fit)))` trên tập huấn luyện, gán `c(RMSE, MAE)` vào `ans`.",
            "ans <- c(0, 0)",
            "fit <- lm(mpg ~ wt + hp, data = mtcars)\nr <- residuals(fit)\nans <- c(sqrt(mean(r^2)), mean(abs(r)))",
            hint="Hàm `residuals(fit)` trả về vector phần dư $y_i - \\hat{y}_i$.",
        ),
        num_prob(
            "R279", "Hồi quy Logistic (glm) và trích Odds Ratio", TOPIC, "medium",
            "Trên `mtcars`, khớp hồi quy logistic dự đoán xe số sàn (`am` nhận 0/1) theo `wt` và `hp`: `fit <- glm(am ~ wt + hp, data = mtcars, family = binomial)`. Tính **Odds Ratio** (`exp(coef(fit))`) cho 2 biến `wt` và `hp` (bỏ hệ số chặn), gán vector độ dài 2 vào `ans`.",
            "ans <- c(0, 0)",
            'fit <- glm(am ~ wt + hp, data = mtcars, family = binomial)\nans <- unname(exp(coef(fit)[c("wt", "hp")]))',
            hint="Trong hồi quy logistic, `exp(beta)` là tỷ số chênh (Odds Ratio).",
        ),
        custom_prob(
            "R280", "Tự viết hàm tính các chỉ số Ma trận nhầm lẫn (Accuracy, Precision, Recall, F1)", TOPIC, "medium",
            "Viết hàm `danh_gia_phan_loai(truth, pred, pos = 'bad')` nhận vector nhãn thật `truth`, nhãn dự đoán `pred` và lớp dương `pos`. Trả về vector số có tên `c(accuracy = ..., precision = ..., recall = ..., f1 = ...)`.",
            "danh_gia_phan_loai <- function(truth, pred, pos = 'bad') {\n  # Tính TP, FP, FN, accuracy, precision, recall, f1\n}\n",
            'danh_gia_phan_loai <- function(truth, pred, pos = "bad") {\n  acc <- mean(truth == pred)\n  tp <- sum(truth == pos & pred == pos)\n  fp <- sum(truth != pos & pred == pos)\n  fn <- sum(truth == pos & pred != pos)\n  prec <- if ((tp + fp) > 0) tp / (tp + fp) else 0\n  rec  <- if ((tp + fn) > 0) tp / (tp + fn) else 0\n  f1   <- if ((prec + rec) > 0) 2 * prec * rec / (prec + rec) else 0\n  c(accuracy = acc, precision = prec, recall = rec, f1 = f1)\n}',
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("danh_gia_phan_loai", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `danh_gia_phan_loai`."))
  f <- get("danh_gia_phan_loai", envir = user_env)
  truth <- c("bad", "bad", "bad", "good", "good", "good", "good", "good")
  pred  <- c("bad", "bad", "good", "bad", "good", "good", "good", "good")
  r <- f(truth, pred, pos = "bad")
  if (!all(c("accuracy", "precision", "recall", "f1") %in% names(r)))
    return(list(passed = FALSE, message = "Thiếu tên các chỉ số trong vector trả về."))
  if (abs(r["accuracy"] - 0.75) > 1e-4 || abs(r["precision"] - 2/3) > 1e-4 || abs(r["recall"] - 2/3) > 1e-4 || abs(r["f1"] - 2/3) > 1e-4)
    return(list(passed = FALSE, message = "Sai giá trị accuracy/precision/recall/f1."))
  list(passed = TRUE, message = "Hàm danh_gia_phan_loai() chính xác!")
}
""",
            hint="Tính `TP = sum(truth == pos & pred == pos)`, `FP`, `FN`, rồi tính `precision = TP/(TP+FP)`, `recall = TP/(TP+FN)`, `F1 = 2*P*R/(P+R)`.",
        ),
        # --- Part 2: ML Workflow Concepts & Validation (R281 - R286) ---
        num_prob(
            "R281", "Chia tập Train/Test 80/20 tái lập với set.seed()", TOPIC, "easy",
            "Trên `iris` (150 dòng), đặt `set.seed(123)`, lấy mẫu ngẫu nhiên không hoàn lại `idx <- sample(seq_len(nrow(iris)), size = 0.8 * nrow(iris))`. Tính chênh lệch trung bình `Sepal.Length` giữa tập train và tập test (`mean(train$Sepal.Length) - mean(test$Sepal.Length)`). Gán vào `ans`.",
            "set.seed(123)\nans <- 0",
            "set.seed(123)\nidx <- sample(seq_len(nrow(iris)), size = 0.8 * nrow(iris))\ntrain <- iris[idx, ]\ntest <- iris[-idx, ]\nans <- mean(train$Sepal.Length) - mean(test$Sepal.Length)",
            hint="Đặt `set.seed(123)` ngay trước `sample()` để tái lập kết quả.",
        ),
        custom_prob(
            "R282", "Viết hàm chia Train/Test phân tầng (Stratified Split) chống lệch lớp", TOPIC, "medium",
            "Viết hàm `chia_phan_tang(df, strata_col, prop = 0.8, seed = 42)` trả về `list(train = ..., test = ...)` sao cho **mỗi nhóm trong `df[[strata_col]]`** đều được chia đúng tỷ lệ `round(n_group * prop)` vào tập `train` và phần còn lại vào `test`.",
            "chia_phan_tang <- function(df, strata_col, prop = 0.8, seed = 42) {\n  # Chia từng nhóm giữ đúng tỷ lệ prop\n}\n",
            "chia_phan_tang <- function(df, strata_col, prop = 0.8, seed = 42) {\n  set.seed(seed)\n  groups <- split(seq_len(nrow(df)), df[[strata_col]])\n  train_idx <- unlist(lapply(groups, function(idx) sample(idx, size = round(length(idx) * prop))))\n  list(train = df[train_idx, , drop = FALSE], test = df[-train_idx, , drop = FALSE])\n}",
            """
check <- function(user_env, stdout, hidden_dir) {
  if (!exists("chia_phan_tang", envir = user_env)) return(list(passed = FALSE, message = "Thiếu hàm `chia_phan_tang`."))
  f <- get("chia_phan_tang", envir = user_env)
  sp <- f(iris, "Species", prop = 0.8, seed = 42)
  if (!is.list(sp) || nrow(sp$train) != 120 || nrow(sp$test) != 30)
    return(list(passed = FALSE, message = "Kích thước train/test phải là 120/30."))
  t_tr <- table(sp$train$Species)
  if (!all(t_tr == 40)) return(list(passed = FALSE, message = "Chưa giữ cân bằng 40 mẫu mỗi loài trong tập train!"))
  list(passed = TRUE, message = "Chia phân tầng (Stratified Split) chuẩn xác!")
}
""",
            hint="Tách chỉ số dòng theo từng lớp bằng `split(seq_len(nrow(df)), df[[strata_col]])` rồi `sample()` trên từng lớp.",
        ),
        df_prob(
            "R283", "Tiền xử lý chống rò rỉ dữ liệu (Anti-Leakage Impute & Scale)", TOPIC, "medium",
            "*(Quy tắc vàng Bài 8)* Cho tập `train` và `test` nhỏ:\n```r\ntrain <- tibble(x = c(10, 20, NA, 30, 40))\ntest  <- tibble(x = c(15, NA, 50))\n```\nHọc `med = median(train$x, na.rm = TRUE)` và sau khi điền `med` cho `train`, học `mu = mean(...)`, `s = sd(...)` **chỉ từ tập `train`**. Áp dụng nguyên `(med, mu, s)` đó lên tập `test` để tạo bảng `ans` gồm 2 cột `x_imputed` và `x_scaled` của tập `test`.",
            "library(dplyr)\ntrain <- tibble(x = c(10, 20, NA, 30, 40))\ntest  <- tibble(x = c(15, NA, 50))\nans <- NULL",
            "library(dplyr)\ntrain <- tibble(x = c(10, 20, NA, 30, 40))\ntest  <- tibble(x = c(15, NA, 50))\nmed <- median(train$x, na.rm = TRUE)\ntr_imp <- if_else(is.na(train$x), med, train$x)\nmu <- mean(tr_imp); s <- sd(tr_imp)\nans <- test |> mutate(x_imputed = if_else(is.na(x), med, x), x_scaled = (x_imputed - mu) / s) |> select(x_imputed, x_scaled)",
            hint="Tuyệt đối không dùng `mean(test$x)` hay `median(test$x)` — mọi tham số phải học từ `train`!",
        ),
        num_prob(
            "R284", "Tự cài đặt K-Fold Cross-Validation (5-fold) cho hồi quy tuyến tính", TOPIC, "hard",
            "Trên `mtcars`, đặt `set.seed(42)`, gán ngẫu nhiên mỗi xe vào 1 trong 5 fold (`folds <- sample(rep(1:5, length.out = nrow(mtcars)))`). Với từng fold `k = 1..5`, huấn luyện `lm(mpg ~ wt + hp, data = mtcars[folds != k, ])`, dự đoán trên `folds == k`, tính RMSE của từng fold, rồi lấy **RMSE trung bình qua 5 fold** gán vào `ans`.",
            "set.seed(42)\nans <- 0",
            "set.seed(42)\nfolds <- sample(rep(1:5, length.out = nrow(mtcars)))\nrmses <- numeric(5)\nfor (k in 1:5) {\n  fit <- lm(mpg ~ wt + hp, data = mtcars[folds != k, ])\n  pr <- predict(fit, newdata = mtcars[folds == k, ])\n  rmses[k] <- sqrt(mean((mtcars$mpg[folds == k] - pr)^2))\n}\nans <- mean(rmses)",
            hint="Vòng lặp `for (k in 1:5)` huấn luyện trên `folds != k` và chấm trên `folds == k`.",
        ),
        num_prob(
            "R285", "So sánh hai mô hình hồi quy bằng 5-fold CV (Overfitting check)", TOPIC, "hard",
            "Trên `mtcars`, đặt `set.seed(7)`, tạo 5 fold `folds <- sample(rep(1:5, length.out = nrow(mtcars)))`. Tính RMSE trung bình 5-fold cho 2 mô hình:\n- Mô hình 1: `mpg ~ wt`\n- Mô hình 2: `mpg ~ wt + hp + factor(cyl)`\n\nGán vector độ dài 2 `c(rmse_m1, rmse_m2)` vào `ans`.",
            "set.seed(7)\nans <- c(0, 0)",
            "set.seed(7)\nfolds <- sample(rep(1:5, length.out = nrow(mtcars)))\ncv_rmse <- function(formula) {\n  mean(vapply(1:5, function(k) {\n    fit <- lm(formula, data = mtcars[folds != k, ])\n    pr <- predict(fit, newdata = mtcars[folds == k, ])\n    sqrt(mean((mtcars$mpg[folds == k] - pr)^2))\n  }, numeric(1)))\n}\nans <- c(cv_rmse(mpg ~ wt), cv_rmse(mpg ~ wt + hp + factor(cyl)))",
            hint="Viết hàm phụ `cv_rmse(formula)` để tránh lặp code cho 2 mô hình.",
        ),
        num_prob(
            "R286", "Phân cụm K-Means trên iris và tính tổng phương sai trong cụm", TOPIC, "medium",
            "Chuẩn hóa 4 cột số của `iris` bằng `X <- scale(iris[, 1:4])`. Đặt `set.seed(42)` và chạy `km <- kmeans(X, centers = 3, nstart = 20)`. Gán tỷ lệ phương sai giải thích `km$betweenss / km$totss` vào `ans`.",
            "set.seed(42)\nans <- 0",
            "X <- scale(iris[, 1:4])\nset.seed(42)\nkm <- kmeans(X, centers = 3, nstart = 20)\nans <- km$betweenss / km$totss",
            hint="Luôn chuẩn hóa (`scale`) trước khi chạy K-Means và đặt `nstart = 20` để ổn định.",
        ),
        # --- Part 3: Practical ML Tasks graded by ml_metrics (R287 - R300) ---
        ml_prob(
            "R287", "ML Hồi quy: Dự đoán giá căn hộ TP.HCM (RMSE <= 0.45)", TOPIC, "easy",
            "*(Lấy cảm hứng từ Bài 8 `can_ho`)*\nTệp `data/train.csv` gồm 380 căn hộ với các biến `quan`, `dien_tich`, `so_phong`, `tuoi_nha`, `tang`, `so_hong` và biến mục tiêu `gia_ty` (tỷ VND). Lưu ý bỏ cột mã định danh `ma_tin` khi huấn luyện!\n\nHãy huấn luyện mô hình hồi quy (vd `lm()`) trên `data/train.csv`, dự đoán cho `data/test_features.csv` và gán kết quả vào biến `pred` (vector số hoặc tibble có cột `.pred`). **Mục tiêu: RMSE ≤ 0.45**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\n# Huấn luyện mô hình và dự đoán vào pred\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- lm(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "rmse", "threshold": 0.45, "op": "<=", "label_col": "gia_ty"},
            hint="Đừng đưa cột `ma_tin` vào công thức `lm()`, nếu không sẽ lỗi unseen levels trên tập test!",
            dataset="ml_can_ho",
        ),
        ml_prob(
            "R288", "ML Hồi quy: Dự đoán giá căn hộ TP.HCM tối ưu MAE (MAE <= 0.35)", TOPIC, "easy",
            "Trên cùng bộ dữ liệu căn hộ `ml_can_ho` (`data/train.csv`, `data/test_features.csv`), xây dựng mô hình dự đoán `gia_ty` đạt **MAE ≤ 0.35** và gán vào `pred`.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- lm(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "mae", "threshold": 0.35, "op": "<=", "label_col": "gia_ty"},
            hint="Mô hình hồi quy tuyến tính đa biến đầy đủ đặc trưng sẽ đạt MAE khoảng ~0.26.",
            dataset="ml_can_ho",
        ),
        ml_prob(
            "R289", "ML Hồi quy: Đạt R² >= 0.90 trên dữ liệu căn hộ TP.HCM", TOPIC, "medium",
            "Dự đoán `gia_ty` trên `data/test_features.csv` sao cho hệ số xác định **$R^2 \\ge 0.90$** (kiểm tra mô hình nắm bắt đúng cả yếu tố `quan`, `dien_tich`, `so_hong`, `tuoi_nha`). Gán vào `pred`.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- lm(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "r2", "threshold": 0.90, "op": ">=", "label_col": "gia_ty"},
            hint="Dùng tất cả các đặc trưng hợp lệ trừ `ma_tin`.",
            dataset="ml_can_ho",
        ),
        ml_prob(
            "R290", "ML Tiền xử lý NA: Dự đoán giá căn hộ khi có dữ liệu thiếu (RMSE <= 0.65)", TOPIC, "medium",
            "Bộ dữ liệu `data/train.csv` và `data/test_features.csv` bị thiếu giá trị (`NA`) ở các cột `tuoi_nha` và `dien_tich`! Hãy điền khuyết bằng trung vị **học từ tập `train`** (áp dụng cho cả `train` và `test_x` để không sinh ra `NA` trong `pred`), huấn luyện mô hình và dự đoán vào `pred`. **Mục tiêu: RMSE ≤ 0.65**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\n# Điền NA từ trung vị của train, huấn luyện và dự đoán\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nmed_tuoi <- median(train$tuoi_nha, na.rm = TRUE)\nmed_dt   <- median(train$dien_tich, na.rm = TRUE)\ntrain <- train |> mutate(tuoi_nha = replace_na(tuoi_nha, med_tuoi), dien_tich = replace_na(dien_tich, med_dt))\ntest_x <- test_x |> mutate(tuoi_nha = replace_na(tuoi_nha, med_tuoi), dien_tich = replace_na(dien_tich, med_dt))\nfit <- lm(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "rmse", "threshold": 0.65, "op": "<=", "label_col": "gia_ty"},
            hint="Nếu không điền `NA` trên `test_x`, `predict()` sẽ trả về `NA` và bị chấm WA ngay lập tức!",
            dataset="ml_can_ho_na",
        ),
        ml_prob(
            "R291", "ML Hồi quy phi tuyến: Dự đoán mức lương IT (RMSE <= 1.80)", TOPIC, "medium",
            "Tệp `data/train.csv` chứa dữ liệu mức lương (`luong`) theo `kinh_nghiem`, `cap_bac`, `ngon_ngu`, `ngoai_ngu`. Lưu ý quan hệ giữa `kinh_nghiem` và `luong` có dạng **đường cong bậc hai** (`poly(kinh_nghiem, 2)` hoặc `I(kinh_nghiem^2)`). Huấn luyện mô hình và gán dự đoán cho `data/test_features.csv` vào `pred`. **Mục tiêu: RMSE ≤ 1.80**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- lm(luong ~ kinh_nghiem + I(kinh_nghiem^2) + ngon_ngu + ngoai_ngu, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "rmse", "threshold": 1.80, "op": "<=", "label_col": "luong"},
            hint="Thêm số hạng bậc hai `I(kinh_nghiem^2)` vào công thức `lm()` để giảm mạnh RMSE.",
            dataset="ml_luong",
        ),
        ml_prob(
            "R292", "ML Hồi quy phi tuyến: Đạt R² >= 0.85 trên dữ liệu lương IT", TOPIC, "medium",
            "Dùng mô hình hồi quy có đặc trưng phi tuyến (hoặc cây quyết định `rpart`) trên dữ liệu lương IT để đạt **$R^2 \\ge 0.85$** trên `data/test_features.csv`. Gán dự đoán vào `pred`.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- lm(luong ~ kinh_nghiem + I(kinh_nghiem^2) + cap_bac + ngon_ngu + ngoai_ngu, data = train)\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "r2", "threshold": 0.85, "op": ">=", "label_col": "luong"},
            hint="Thêm `I(kinh_nghiem^2)` cùng `ngon_ngu` và `ngoai_ngu`.",
            dataset="ml_luong",
        ),
        ml_prob(
            "R293", "ML Cây hồi quy (rpart): Dự đoán giá căn hộ với Decision Tree", TOPIC, "medium",
            "Dùng gói `rpart` (`rpart(gia_ty ~ ..., data = train, method = 'anova')`) để xây dựng mô hình cây quyết định hồi quy dự đoán giá căn hộ trên `data/test_features.csv`. Gán vào `pred`. **Mục tiêu: RMSE ≤ 0.85**.",
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- rpart(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train, method = "anova", control = rpart.control(cp = 0.005))\npred <- predict(fit, newdata = test_x)',
            {"task": "regression", "metric": "rmse", "threshold": 0.85, "op": "<=", "label_col": "gia_ty"},
            hint="Có thể giảm `cp = 0.005` trong `rpart.control()` để cây phân nhánh chi tiết hơn.",
            dataset="ml_can_ho",
        ),
        ml_prob(
            "R294", "ML Phân loại tín dụng: Dự đoán rủi ro vỡ nợ (Accuracy >= 0.78)", TOPIC, "easy",
            "*(Lấy cảm hứng từ Bài 8 `credit_data`)*\nTệp `data/train.csv` chứa 450 hồ sơ vay (`thu_nhap`, `no_hien_tai`, `tuoi`, `lich_su_tre`, `tham_nien`) và nhãn `status` (`'bad'` hoặc `'good'`). Huấn luyện mô hình phân loại (vd `glm(..., family = binomial)`), dự đoán nhãn `'bad'`/`'good'` cho `data/test_features.csv` và gán vào `pred`. **Mục tiêu: Accuracy ≥ 0.78**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("good", nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE) |> mutate(y = as.integer(status == "bad"))\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- glm(y ~ thu_nhap + no_hien_tai + tuoi + lich_su_tre + tham_nien, data = train, family = binomial)\nprob_bad <- predict(fit, newdata = test_x, type = "response")\npred <- ifelse(prob_bad >= 0.5, "bad", "good")',
            {"task": "classification", "metric": "accuracy", "threshold": 0.78, "op": ">=", "label_col": "status", "positive_class": "bad"},
            hint="Chú ý dùng `type = 'response'` trong `predict(glm_fit, ...)` để lấy xác suất từ 0 đến 1!",
            dataset="ml_tin_dung",
        ),
        ml_prob(
            "R295", "ML Phân loại tín dụng: Tối ưu F1-Score bắt nợ xấu (F1 >= 0.60)", TOPIC, "medium",
            "Trên bộ dữ liệu tín dụng `ml_tin_dung`, lớp cần quan tâm là `'bad'` (vỡ nợ). Xây dựng mô hình phân loại dự đoán `'bad'`/`'good'` vào `pred` sao cho **F1-Score (lớp `'bad'`) ≥ 0.60**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("good", nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE) |> mutate(y = as.integer(status == "bad"))\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- glm(y ~ thu_nhap + no_hien_tai + tuoi + lich_su_tre + tham_nien, data = train, family = binomial)\nprob_bad <- predict(fit, newdata = test_x, type = "response")\npred <- ifelse(prob_bad >= 0.45, "bad", "good")',
            {"task": "classification", "metric": "f1", "threshold": 0.60, "op": ">=", "label_col": "status", "positive_class": "bad"},
            hint="Bạn có thể điều chỉnh ngưỡng xác suất quanh `0.40–0.50` để cân bằng Precision và Recall.",
            dataset="ml_tin_dung",
        ),
        ml_prob(
            "R296", "ML Điều chỉnh ngưỡng xác suất: Ưu tiên bắt hồ sơ nợ xấu (Recall >= 0.75)", TOPIC, "medium",
            "*(Kỹ thuật nghiệp vụ Bài 8)* Trong chấm điểm tín dụng, bỏ sót khách hàng vỡ nợ (`'bad'`) gây thiệt hại rất lớn. Hãy hạ ngưỡng xác suất (vd từ `0.5` xuống `0.30`) trên mô hình logistic để đạt **Recall (độ nhạy lớp `'bad'`) ≥ 0.75** mà vẫn giữ dự đoán hợp lý. Gán nhãn vào `pred`.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("good", nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE) |> mutate(y = as.integer(status == "bad"))\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- glm(y ~ thu_nhap + no_hien_tai + tuoi + lich_su_tre + tham_nien, data = train, family = binomial)\nprob_bad <- predict(fit, newdata = test_x, type = "response")\npred <- ifelse(prob_bad >= 0.30, "bad", "good")',
            {"task": "classification", "metric": "recall", "threshold": 0.75, "op": ">=", "label_col": "status", "positive_class": "bad"},
            hint="Hạ ngưỡng xác suất xuống ~0.30 giúp tăng mạnh Recall lớp `'bad'`.",
            dataset="ml_tin_dung",
        ),
        ml_prob(
            "R297", "ML Dự đoán rời bỏ khách hàng (Churn): Accuracy >= 0.75", TOPIC, "easy",
            "Tệp `data/train.csv` chứa 420 khách hàng (`so_thang`, `phi_hang_thang`, `so_lan_khieu_nai`, `hop_dong`) và nhãn `roi_bo` (`'yes'` / `'no'`). Huấn luyện mô hình phân loại và dự đoán nhãn `'yes'`/`'no'` cho `data/test_features.csv` vào `pred`. **Mục tiêu: Accuracy ≥ 0.75**.",
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("no", nrow(test_x))',
            'library(tidyverse)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE) |> mutate(y = as.integer(roi_bo == "yes"))\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- glm(y ~ so_thang + phi_hang_thang + so_lan_khieu_nai + hop_dong, data = train, family = binomial)\nprob <- predict(fit, newdata = test_x, type = "response")\npred <- ifelse(prob >= 0.5, "yes", "no")',
            {"task": "classification", "metric": "accuracy", "threshold": 0.75, "op": ">=", "label_col": "roi_bo", "positive_class": "yes"},
            hint="Dùng `glm(..., family = binomial)` với đủ 4 biến dự báo.",
            dataset="ml_roi_bo",
        ),
        ml_prob(
            "R298", "ML Dự đoán Churn bằng Cây quyết định (rpart) đạt F1 >= 0.55", TOPIC, "medium",
            "Dùng cây quyết định `rpart::rpart(factor(roi_bo) ~ ., data = train, method = 'class')` và `predict(..., type = 'class')` dự đoán khách hàng rời bỏ (`'yes'`/`'no'`) vào `pred`. **Mục tiêu: F1 (lớp `'yes'`) ≥ 0.55**.",
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("no", nrow(test_x))',
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- rpart(factor(roi_bo) ~ so_thang + phi_hang_thang + so_lan_khieu_nai + hop_dong, data = train, method = "class")\npred <- as.character(predict(fit, newdata = test_x, type = "class"))',
            {"task": "classification", "metric": "f1", "threshold": 0.55, "op": ">=", "label_col": "roi_bo", "positive_class": "yes"},
            hint="Dùng `predict(fit, newdata = test_x, type = 'class')` để lấy trực tiếp nhãn lớp từ cây `rpart`.",
            dataset="ml_roi_bo",
        ),
        ml_prob(
            "R299", "ML Phân loại đa lớp (3 lớp A/B/C) bằng Cây quyết định rpart", TOPIC, "medium",
            "Tệp `data/train.csv` gồm 3 đặc trưng số `x1`, `x2`, `x3` và biến mục tiêu 3 lớp `loai` (`'A'`, `'B'`, `'C'`). Dùng `rpart(..., method = 'class')` huấn luyện và dự đoán nhãn cho `data/test_features.csv` vào `pred`. **Mục tiêu: Accuracy ≥ 0.90**.",
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\npred <- rep("A", nrow(test_x))',
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit <- rpart(factor(loai) ~ x1 + x2 + x3, data = train, method = "class")\npred <- as.character(predict(fit, newdata = test_x, type = "class"))',
            {"task": "classification", "metric": "accuracy", "threshold": 0.90, "op": ">=", "label_col": "loai", "positive_class": "A"},
            hint="Cây quyết định `rpart` hỗ trợ tự nhiên phân loại đa lớp với `method = 'class'`.",
            dataset="ml_phan_loai_3lop",
        ),
        ml_prob(
            "R300", "Thử thách tổng kết ML: Ensemble kết hợp lm() và rpart() dự đoán giá căn hộ (RMSE <= 0.42)", TOPIC, "hard",
            "*(Bài tổng kết số 300!)* Trên dữ liệu căn hộ TP.HCM (`ml_can_ho`), hãy huấn luyện đồng thời 2 mô hình:\n1. Mô hình tuyến tính `lm()` (chọn đúng đặc trưng, bỏ `ma_tin`)\n2. Cây quyết định hồi quy `rpart()`\n\nKết hợp dự đoán bằng trung bình có trọng số (vd `0.85 * pred_lm + 0.15 * pred_tree`) hoặc tối ưu mô hình tuyến tính để đạt **RMSE ≤ 0.42** trên tập test ẩn. Gán vào `pred` (hoặc tibble có cột `.pred`).",
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\n# Kết hợp mô hình và gán dự đoán vào pred\npred <- rep(0, nrow(test_x))',
            'library(tidyverse)\nlibrary(rpart)\ntrain <- read_csv("data/train.csv", show_col_types = FALSE)\ntest_x <- read_csv("data/test_features.csv", show_col_types = FALSE)\nfit_lm <- lm(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train)\nfit_tr <- rpart(gia_ty ~ quan + dien_tich + so_phong + tuoi_nha + tang + so_hong, data = train, method = "anova", control = rpart.control(cp = 0.005))\npred <- tibble(.pred = 0.9 * predict(fit_lm, newdata = test_x) + 0.1 * predict(fit_tr, newdata = test_x))',
            {"task": "regression", "metric": "rmse", "threshold": 0.42, "op": "<=", "label_col": "gia_ty"},
            hint="Judge Engine hỗ trợ cả vector số thuần lẫn tibble có cột `.pred` chuẩn `tidymodels`!",
            dataset="ml_can_ho",
        ),
    ]

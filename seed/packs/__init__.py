"""Shared problem specification builders for R-OJ 300-problem bank."""
import re
import unicodedata


def slugify(code: str, title: str) -> str:
    txt = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    txt = txt.replace("đ", "d").replace("Đ", "d")
    txt = re.sub(r"[^a-zA-Z0-9]+", "-", txt.lower()).strip("-")
    return f"{code.lower()}-{txt[:48].rstrip('-')}"


def make_problem(
    *,
    code: str,
    title: str,
    topic: str,
    difficulty: str,
    description_md: str,
    starter_code: str,
    reference_solution: str,
    grader_type: str,
    grader_config: dict | None = None,
    checker_code: str = "",
    hint_md: str = "",
    dataset_name: str = "",
    time_limit_sec: int = 10,
) -> dict:
    return {
        "code": code,
        "slug": slugify(code, title),
        "title": title,
        "topic": topic,
        "difficulty": difficulty,
        "status": "published",
        "description_md": description_md.strip(),
        "hint_md": hint_md.strip(),
        "starter_code": starter_code.strip() + "\n",
        "reference_solution": reference_solution.strip() + "\n",
        "grader_type": grader_type,
        "grader_config": grader_config or {},
        "checker_code": checker_code.strip(),
        "dataset_name": dataset_name,
        "time_limit_sec": time_limit_sec,
    }


def num_prob(
    code, title, topic, difficulty, desc, starter, ref,
    *, var="ans", tolerance=1e-4, check_names=False, hint="", dataset="", expected=None
):
    cfg = {"var": var, "tolerance": tolerance, "check_names": check_names}
    if expected is not None:
        cfg["expected"] = expected
    else:
        cfg["expected_r"] = f"local({{\n{ref}\n{var}\n}})"
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="numeric_tolerance", grader_config=cfg,
        hint_md=hint, dataset_name=dataset,
    )


def df_prob(
    code, title, topic, difficulty, desc, starter, ref,
    *, var="ans", tolerance=1e-4, ignore_col_order=False, ignore_row_order=False,
    strict_factor=False, check_ungrouped=False, hint="", dataset=""
):
    cfg = {
        "var": var,
        "tolerance": tolerance,
        "ignore_col_order": ignore_col_order,
        "ignore_row_order": ignore_row_order,
        "strict_factor": strict_factor,
        "check_ungrouped": check_ungrouped,
        "expected_r": f"local({{\n{ref}\n{var}\n}})",
    }
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="dataframe", grader_config=cfg,
        hint_md=hint, dataset_name=dataset,
    )


def exact_prob(code, title, topic, difficulty, desc, starter, ref, expected, *, hint="", dataset=""):
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="exact_output", grader_config={"expected": expected, "strip_whitespace": True},
        hint_md=hint, dataset_name=dataset,
    )


def ggplot_prob(code, title, topic, difficulty, desc, starter, ref, cfg, *, hint="", dataset=""):
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="ggplot", grader_config=cfg,
        hint_md=hint, dataset_name=dataset, time_limit_sec=15,
    )


def ml_prob(code, title, topic, difficulty, desc, starter, ref, cfg, *, hint="", dataset, time_limit_sec=20):
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="ml_metrics", grader_config=cfg,
        hint_md=hint, dataset_name=dataset, time_limit_sec=time_limit_sec,
    )


def custom_prob(code, title, topic, difficulty, desc, starter, ref, checker, *, hint="", dataset="", time_limit_sec=10):
    return make_problem(
        code=code, title=title, topic=topic, difficulty=difficulty,
        description_md=desc, starter_code=starter, reference_solution=ref,
        grader_type="custom_checker", grader_config={}, checker_code=checker,
        hint_md=hint, dataset_name=dataset, time_limit_sec=time_limit_sec,
    )

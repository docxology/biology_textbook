"""Exercise Markdown table annotation on small, isolated documents."""

from pathlib import Path

import pytest

from biology.crossref.table_captions import (
    CaptionPolicy,
    annotate_manuscript,
    apply_annotations,
    build_caption_text,
    polish_caption_text,
    polish_manuscript_captions,
)


@pytest.mark.parametrize(
    ("heading", "headers", "rows", "expected"),
    [
        ("", ["Cost"], 2, "Worked example (Cost)."),
        ("Part A", ["Month"], 2, "Sample data for Part A."),
        ("Budget", ["Cost"], 3, "Budget: Cost and related columns."),
        ("", ["Month", "Cost"], 3, "Summary table: Month and Cost."),
        ("", ["Cost"], 3, "Summary table: Cost."),
    ],
)
def test_caption_falls_back_to_available_context(
    heading: str, headers: list[str], rows: int, expected: str
) -> None:
    assert build_caption_text(heading, headers, rows) == expected


def test_annotation_reserves_ids_across_files_and_leaves_generated_tables_alone(tmp_path: Path) -> None:
    unit = tmp_path / "unit_I"
    unit.mkdir()
    chapter = unit / "budget.md"
    # A previously published label, outside the files eligible for rewriting.
    (tmp_path / "index.md").write_text(r"\label{tbl:unit_I_budget_month}", encoding="utf-8")
    table = "| Month | Cost |\n| --- | --- |\n| May | 7 |\n"
    generated = f"<!-- toc-navigation-start -->\n{table}<!-- toc-navigation-end -->\n"
    source = f"{table}\n{table}\n{generated}"
    chapter.write_text(source, encoding="utf-8")

    results, count = annotate_manuscript(tmp_path)
    assert count == 0
    assert chapter.read_text(encoding="utf-8") == source
    (result,) = results
    assert result.path == chapter
    assert result.low_confidence == (1, 5)
    assert [row.tbl_id for row in result.annotations] == ["unit_I_budget_month_2", "unit_I_budget_month_3"]

    assert annotate_manuscript(tmp_path, write=True) == (results, 1)
    revised = chapter.read_text(encoding="utf-8")
    assert revised == (
        f": Worked example (Month). {{#tbl:unit_I_budget_month_2}}\n{table}\n"
        f": Worked example (Month). {{#tbl:unit_I_budget_month_3}}\n{table}\n{generated}"
    )
    assert annotate_manuscript(tmp_path, write=True) == ([], 0)
    assert not apply_annotations(chapter, ())
    assert chapter.read_text(encoding="utf-8") == revised


def test_polishing_preserves_attributes_and_converges(tmp_path: Path) -> None:
    source = tmp_path / "costs.md"
    original = (
        ": Monthly breakdown {#tbl:cost .compact}\n"
        ": Worked example data for Part A {#tbl:sample}\n"
        ": Monthly totals\n"
        ": Annual totals.\n"
    )
    source.write_text(original, encoding="utf-8")
    assert polish_manuscript_captions(tmp_path) == (0, 4)
    assert source.read_text(encoding="utf-8") == original
    assert polish_manuscript_captions(tmp_path, write=True) == (1, 4)
    assert source.read_text(encoding="utf-8") == (
        ": Monthly breakdown. {#tbl:cost .compact}\n"
        ": Sample data for Part A. {#tbl:sample}\n"
        ": Monthly totals.\n"
        ": Annual totals.\n"
    )
    assert polish_manuscript_captions(tmp_path, write=True) == (0, 4)


def test_redundant_worked_example_prefix_is_reduced_to_one() -> None:
    caption = "Worked example data for Worked Example: Costs"
    assert polish_caption_text(caption) == "Worked example: Costs."


def test_editorial_override_applies_only_to_its_table_id() -> None:
    policy = CaptionPolicy(overrides={"budget": "Approved monthly budget."})
    assert polish_caption_text("Draft", tbl_id="budget", policy=policy) == "Approved monthly budget."
    assert polish_caption_text("Draft", tbl_id="other", policy=policy) == "Draft."

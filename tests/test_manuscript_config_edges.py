"""Check that malformed configuration entries do not displace sibling documents."""

from pathlib import Path

import pytest

from biology.maintenance import manuscript_walker as walker


@pytest.fixture
def manuscript(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    root = tmp_path / "docs" / "manuscript"
    root.mkdir(parents=True)
    monkeypatch.setattr(walker, "MANUSCRIPT", root)
    return root


def test_invalid_sections_do_not_register_files(manuscript: Path) -> None:
    (manuscript / "config.yaml").write_text(
        "front_matter: []\nunits: {id: draft}\nappendices: false\n",
        encoding="utf-8",
    )
    assert walker.configured_manuscript_surfaces() == []
    assert walker.configured_chapter_title_by_path() == {}


def test_chapter_titles_and_reading_order_survive_bad_neighbors(manuscript: Path) -> None:
    (manuscript / "config.yaml").write_text(
        """\
front_matter:
  files: [null, {file: preface.md}]
units:
  - draft
  - id: 42
  - id: first
    chapters: pending
  - id: second
    directory: notes
    chapters:
      - null
      - {file: hidden.md, title: Draft, enabled: false}
      - {file: 7, title: Bad}
      - {file: costs.md, title: Costs}
      - {file: totals.md}
appendices:
  labs: pending
  questions:
    - null
    - {unit: 42, files: []}
    - {unit: first, files: pending}
    - unit: second
      files: [null, {file: recap.md}]
  reference: [null, {file: glossary.md}, {file: index.md}]
""",
        encoding="utf-8",
    )
    surfaces = walker.configured_manuscript_surfaces()
    assert [(item.category, item.path.relative_to(manuscript).as_posix()) for item in surfaces] == [
        ("front_matter", "preface.md"),
        ("unit_intro", "first/unit_intro.md"),
        ("unit_intro", "notes/unit_intro.md"),
        ("chapter", "notes/costs.md"),
        ("chapter", "notes/totals.md"),
        ("question", "questions/second/recap.md"),
        ("appendix", "glossary.md"),
        ("appendix", "appendices/index.md"),
    ]
    assert walker.configured_chapter_files() == [manuscript / "notes/costs.md", manuscript / "notes/totals.md"]
    assert walker.configured_chapter_title_by_path() == {manuscript / "notes/costs.md": "Costs"}


def test_malformed_reference_list_keeps_valid_front_matter(manuscript: Path) -> None:
    (manuscript / "config.yaml").write_text(
        "front_matter: {files: [{file: title.md}]}\nappendices: {reference: pending}\n",
        encoding="utf-8",
    )
    (title,) = walker.configured_manuscript_surfaces()
    assert (title.category, title.path) == ("front_matter", manuscript / "title.md")

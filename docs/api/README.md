# API index — biology_textbook

This directory is the Template docs-layout entry point for the public API.
The detailed curated reference lives at [../api_reference.md](../api_reference.md)
(module tables, signatures, and maintenance notes); keep that file in sync with
user-facing exports under `src/biology/`, `src/mermaid/`, and `src/visualization/`.

| Package | Location | Public surface |
| --- | --- | --- |
| `biology` | `src/biology/` | Domain model subpackages (foundations, biochemistry, cell, genetics, evolution, ecology, physiology, microbiology, botany, neuroscience), numerics/constants, metadata, crossref/quality/enrichment/answer-refinement/curriculum-sync/visual-contract maintenance packages |
| `mermaid` | `src/mermaid/` | Registered diagram specs/loader (`ALL_BIOLOGY_DIAGRAMS`) and strict PNG renderer |
| `visualization` | `src/visualization/` | Registered quantitative figure generators (`ALL_FIGURE_GENERATORS`) and CVD palette |

## Script CLIs

Thin project-local entry points live in `scripts/`; see
[scripts/README.md](../../scripts/README.md) for exact commands and outputs
(including `audit_textbook_quality.py`, `audit_publication_readiness.py`,
`audit_current_claims.py`, `sync_assessment_metadata.py`,
`audit_visual_contracts.py`, `generate_figures.py`, `generate_diagrams.py`, and
`render_textbook.py`).

## Verification

- API drift/links are checked by the documentation and invariant tests; run
  `uv run --frozen --extra dev python scripts/audit_publication_readiness.py --check`.
- `docs/api_reference.md` states the curated maintenance rule: add a row for new
  user-facing exports and reconcile with `rg '^\s*def ' src/biology`.

# Manuscript Status

- **Project:** biology_textbook
- **Manuscript title:** Introduction to Biology
- **Repo type:** Open textbook manuscript with accompanying Python teaching models
- **Version:** 2026.12.12 (documentation standard; repo/edition versions below)
- **Revision:** `c762fd99dfc3229cbebd1e3243fdb8a665b3967d` (`git rev-parse HEAD`)
- **Location:** `docs/manuscript/`; `config.yaml` controls source selection and ordering.
- **Status file purpose:** Locate the authored manuscript and record its scope,
  evidence, and configured publication decision. It does not certify publication
  readiness.

## Repo type and version

The repository pairs an authored introductory-biology textbook with a Python
source package for teaching models, figure generation, and validation. The
manuscript configuration names book edition `1.1` and software version `2.0.0`;
both are release candidates, not a published release.

## Scope

This status covers the authored manuscript source under `docs/manuscript/`:
front matter, the systems prelude and the configured units (44 body chapters),
the lab packets, the question banks, reference appendices A–G, preamble, and
bibliography. It does not certify scientific accuracy, accessibility, or
full-text citation verification. Those remain separate review and validation
states.

## Sections

Sections and ordering are defined in `config.yaml`; filenames are semantic
slugs and numbering is assigned at render time. The configured order is front
matter and preface, the systems prelude, the configured units, labs, question
banks, reference appendices A–G, and references. See [`README.md`](README.md#sections).

## Evidence

- Renderer: `scripts/render_textbook.py` (validates the live config, stages
  `output/manuscript/`, and renders through the template library).
- Source map and build prerequisites: [`README.md`](README.md) and
  [`../pipeline_guide.md`](../pipeline_guide.md).
- Composition workflow and stable IDs: [`../composable_authoring.md`](../composable_authoring.md).
- Invariant tests and limits: [`../testing_guide.md`](../testing_guide.md).
- Current claims ledger: `current_claims.yaml`, checked by
  `scripts/audit_current_claims.py --check`.
- Publication gate: `scripts/audit_publication_readiness.py --check` (add
  `--full` for tests, analysis, fresh render, and strict PDF-log checks).

A green structural test or citation closure is not empirical validation, and a
local render is not a remote publication receipt.

## Generated and duplicate directories

- `output/manuscript/` is complete render staging, atomically replaced on each
  render. It is generated output, not source.
- `docs/manuscript/reader/config.yaml` is a bounded foundations-reader export
  configuration, not a second full manuscript tree.
- The repository has no root `manuscript/` duplicate. `docs/manuscript/` is the
  sole maintained manuscript source.

## Publication decision

From `docs/manuscript/config.yaml`, `publication.doi` is empty and
`doi_status` is "Not deposited for edition 1.1". The configured
`prior_edition_doi` `10.5281/zenodo.20286478` identifies the prior 1.0.0 release. The
manuscript edition `1.1` and software `2.0.0` are unreleased. This file invents
no venue, DOI, or new deposition.

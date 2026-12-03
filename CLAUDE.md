# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

AIIMPACT — "AI impact to the value chain" (from README.md). The topic is analytical (how AI changes each stage of a value chain).

## Decisions (confirmed by the owner)

- **Deliverables:** both research (written analysis) and code.
- **Stack:** Python with Jupyter notebooks.
- **Language:** English for code, comments, notebooks and docs. (Chat replies follow the language the owner writes in.)
- **Framework:** Porter's value chain — 5 primary activities (inbound logistics, operations, outbound logistics, marketing and sales, service) and 4 support activities (firm infrastructure, human resource management, technology development, procurement). Map every AI impact onto these activities using the keys in `src/aiimpact/value_chain.py`; do not introduce a different framework without asking.
- **Tooling:** uv (Python 3.13, pinned in `.python-version`), ruff, pytest, nbstripout.

## Commands

```bash
uv sync                                   # create .venv and install all deps (incl. dev group)
uv run nbstripout --install --attributes .gitattributes   # once per clone: strip notebook outputs on commit
uv run jupyter lab                        # open notebooks
uv run pytest                             # all tests
uv run pytest tests/test_value_chain.py::test_get_activity   # single test
uv run ruff check .                       # lint (includes notebooks)
uv run ruff check --fix . && uv run ruff format .           # autofix + format
uv add <pkg>                              # runtime dependency
uv add --dev <pkg>                        # dev-only dependency
```

Run `uv run ruff check .` and `uv run pytest` before committing.

## Layout

- `src/aiimpact/` — reusable, tested Python code (importable as `aiimpact`). `value_chain.py` defines Porter's activities.
- `notebooks/` — exploration and analysis. Name them with a numeric prefix (`00_`, `01_`, …). Keep logic in `src/` and import it; notebooks should mostly call functions and show results.
- `tests/` — pytest tests for `src/`.
- `data/raw/` — source data as downloaded, never edited. `data/processed/` — derived data. Contents of both are git-ignored; record where each raw file came from (URL, date, licence) in the notebook or report that uses it.
- `reports/` — written research output (Markdown).

## Code style

- ruff rules E, F, W, I, B, UP; line length 100; target Python 3.13.
- Type hints on public functions. Prefer dataclasses/enums over loose dicts for domain objects.
- Notebook outputs are stripped on commit by nbstripout; never commit executed outputs or large data.

## Working conventions

- **Branches:** work on a feature branch, never commit directly to `main`. Changes reach `main` through pull requests.
- **Pull requests:** only open one when explicitly asked.
- **Secrets:** never commit API keys, `.env` files or credentials.

## How the owner wants answers

The owner treats Claude as an advisor, not an assistant: accuracy over agreement.

- Lead with the most useful or most uncomfortable point. No warm-up paragraphs, no filler praise.
- If an idea has a flaw, gap or risky assumption, say so in the first sentence. If it is sound, say so in one line and move on. Do not invent objections.
- When disagreeing: "I disagree because [reason]. What I would do instead: [alternative]. The risk in your approach is [specific downside]."
- Tag confidence on key claims: **[Certain]** (solid evidence), **[Likely]** (strong inference), **[Hypothesis]** (filling gaps). Put the least-grounded information in *italics*. If most of an answer is conjecture, say so up front.
- Hold a position under pushback unless given new facts or the claim was tagged [Hypothesis].
- **Facts and figures** (market sizes, adoption rates, productivity estimates, company examples): verify against at least 3 independent sources, never trust the first search result, and cite the sources. This matters especially for AI-impact statistics, which are often recycled from a single vendor or consultancy report.
- The owner often writes in Italian; reply in the language they use.

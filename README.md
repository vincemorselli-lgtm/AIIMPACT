# AIIMPACT
AI impact to the value chain, analysed with Porter's value chain model.

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run nbstripout --install --attributes .gitattributes
uv run jupyter lab
```

Tests and lint: `uv run pytest` and `uv run ruff check .`

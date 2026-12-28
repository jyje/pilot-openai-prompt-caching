<div align="center">

# 🚀 OpenAI Prompt Caching

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

Compare three requests with a shared service directory. A cache hit is not guaranteed.

## Offline preview and tests

```sh
cd src
python3.12 main.py
uv sync --extra notebook
uv run pytest -q
```

## Live API run

Install uv and set OPENAI_API_KEY in your environment. Live requests incur charges. Override the default model with OPENAI_MODEL.

```sh
uv run main.py --live
```

[Experiment notes (KO)](docs/00-research-plan.md) · [OpenAI Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching)

<!-- case -->
## Measure cache reuse in service ownership lookups

[Run in Jupyter](src/notebooks/01-ownership.ipynb) · [Python](src/case01_ownership/main.py) · [CI](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/ci.yml)

```sh
# From src/
uv run --extra notebook jupyter lab notebooks/01-ownership.ipynb
```

Offline examples use fixtures. Set OPENAI_API_KEY before starting Jupyter and switch LIVE to True for billable requests. Keep credentials out of cells.

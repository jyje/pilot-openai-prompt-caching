<div align="center">

# 🚀 OpenAI Prompt Caching

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

## Sample notebooks

- [01 Look up the team responsible for a service](src/notebooks/01-ownership.ipynb) · [Python](src/case01_ownership/sample.py)
- [02 Look up a region in the model routing table](src/notebooks/02-routing.ipynb) · [Python](src/case02_routing/sample.py)
- [03 Look up a log retention policy](src/notebooks/03-retention.ipynb) · [Python](src/case03_retention/sample.py)
- [04 Compare GPU quotas before and after a table update](src/notebooks/04-quota.ipynb) · [Python](src/case04_quota/sample.py)

Every notebook uses the same [Python runner](src/report.py). Offline fixtures demonstrate the workflow. Only live calls measure model performance.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/live.yml)

Replace the Actions secret OPENAI_API_KEY. Run the workflow on main with a sample number. Preview is free. Use live for billable requests. Use public, synthetic inputs only. Artifacts expire after 14 days. Select publish to save completed live results to a separate results branch.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode live
```

gpt-6-luna · short context, USD / 1M tokens · input 0.10 · cache read 0.01 · 30m write 0.125 · output 0.50 · Batch × 0.5

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · Estimated from reported usage. Actual charges may differ.

## Full live verification

[GitHub Actions](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/live-verification.yml) runs all 4 cases against the live OpenAI API. Each run summary links to a permanent public report with the complete input, observed response, reasoning-summary availability, and acceptance criteria.

The earlier run covered [case 01 preview](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52410137500). The full workflow repeats every case with the same evidence format. [Verification method](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

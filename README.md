<div align="center">

# 🚀 OpenAI Prompt Caching

Measure cache reads and writes for shared prefixes, prompt ordering, and catalog updates.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [Notebooks](#sample-notebooks) · [Full verification](#full-live-verification) · [Public index](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**4/4** scenarios passed · [Latest successful CI](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52427673281/attempts/1) · [Public report](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1)
<!-- verification:latest:end -->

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

### Results from live cache reads and writes

The table quotes the model outputs and API measurements. The read counts are shown in request order. [Case-by-case evidence](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1)

| Case | Sample query and actual output | Measured result |
|---|---|---|
| 01 Service ownership | `Return only the owner for service-002.` → `team-3` | Repeated cache reads `[0, 2252, 2252]`. |
| 02 Routing table | `Return only the region for service-002.` → `zone-3` | Question first `[0, 0, 0]` · catalog first `[0, 2252, 2252]`. |
| 03 Retention policy | `Return only the retention for service-002.` → `3 days` | 122-token prompt `[0, 0, 0]` · 2,264-token prompt `[0, 2252, 2252]`. |
| 04 Quota update | `Return only the quota for service-125.` → `32 GPUs` after the edit | The first edited request read **1,128** tokens from the unchanged prefix and wrote **1,124** tokens for the changed suffix. |

**Correct answer, no cache reuse.** Putting the changing question first still returned `zone-3` for service 002, but each of the three requests read **0** cached tokens. The initial full CI also recorded zero reads across all four cases before explicit breakpoints were added. [Initial zero-read run](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52426963591-1)

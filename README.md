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
python3.12 -m unittest -v
```

## Live API run

Install uv and set OPENAI_API_KEY in your environment. Live requests incur charges. Override the default model with OPENAI_MODEL.

```sh
uv run main.py --live
```

[Experiment notes (KO)](docs/00-research-plan.md) · [OpenAI Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching)

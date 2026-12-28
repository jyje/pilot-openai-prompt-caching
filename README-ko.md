<div align="center">

# 🚀 OpenAI Prompt Caching

![Python](https://img.shields.io/badge/Python-3.12-blue) ![uv](https://img.shields.io/badge/uv-project-purple)

[English](README.md) · [한국어](README-ko.md)

</div>

같은 서비스 목록에 서로 다른 질문을 3번 보냅니다. 캐시 적중은 보장되지 않습니다.

## 오프라인 미리보기와 테스트

```sh
cd src
python3.12 main.py
uv sync --extra notebook
uv run pytest -q
```

## 실제 API 실행

uv를 설치하고 환경 변수 `OPENAI_API_KEY`를 설정하세요. 실제 요청에는 비용이 발생합니다. 모델은 `OPENAI_MODEL`로 변경할 수 있습니다.

```sh
uv run main.py --live
```

[실험 기록](docs/00-research-plan.md) · [OpenAI Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching)

<!-- case -->
## 서비스 담당 팀 조회 시 캐시 효과 측정

[주피터에서 실행](src/notebooks/01-ownership.ipynb) · [Python](src/case01_ownership/main.py) · [CI](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/ci.yml)

```sh
# From src/
uv run --extra notebook jupyter lab notebooks/01-ownership.ipynb
```

기본값은 모의 응답입니다. 실제 호출은 OPENAI_API_KEY를 환경 변수로 설정한 뒤 LIVE를 True로 바꾸세요. 노트북 실행 결과에 키를 저장하지 마세요.

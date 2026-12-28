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
python3.12 -m unittest -v
```

## 실제 API 실행

uv를 설치하고 환경 변수 `OPENAI_API_KEY`를 설정하세요. 실제 요청에는 비용이 발생합니다. 모델은 `OPENAI_MODEL`로 변경할 수 있습니다.

```sh
uv run main.py --live
```

[실험 기록](docs/00-research-plan.md) · [OpenAI Prompt Caching](https://developers.openai.com/api/docs/guides/prompt-caching)

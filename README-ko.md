<div align="center">

# 🚀 OpenAI Prompt Caching

공통 접두사, 질문 순서, 카탈로그 변경에 따른 캐시 읽기·쓰기를 측정합니다.

[![Python 3.12](https://img.shields.io/badge/Python-3.12-3776AB)](https://www.python.org/)
[![OpenAI model](https://img.shields.io/badge/OpenAI-gpt--6--luna-10A37F)](https://developers.openai.com/api/docs/models/gpt-6-luna)
[![Jupyter](https://img.shields.io/badge/Notebooks-Jupyter-F37626)](https://jupyter.org/)
[![uv](https://img.shields.io/badge/Dependencies-uv-6B4FBB)](https://docs.astral.sh/uv/)

[English](README.md) · [한국어](README-ko.md) · [예제 노트북](#실제-사용-사례) · [전체 검증](#전체-실제-api-검증) · [공개 인덱스](https://github.com/jyje/pilot-openai-llm/blob/main/verification/README.md#published-verification-index)

<!-- verification:latest:start -->
**4/4** 사례 통과 · [최신 성공 CI](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52427673281/attempts/1) · [공개 보고서](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1)
<!-- verification:latest:end -->

</div>

## 실제 사용 사례

- [01 서비스 담당 팀 조회](src/notebooks/01-ownership.ipynb) · [Python](src/case01_ownership/sample.py)
- [02 모델 라우팅 표에서 리전 조회](src/notebooks/02-routing.ipynb) · [Python](src/case02_routing/sample.py)
- [03 로그 보존 정책 조회](src/notebooks/03-retention.ipynb) · [Python](src/case03_retention/sample.py)
- [04 GPU 할당량 표 수정 전후 비교](src/notebooks/04-quota.ipynb) · [Python](src/case04_quota/sample.py)

모든 노트북이 공통 [Python 실행 코드](src/report.py)를 사용합니다. 모의 응답으로 먼저 실행하고 실제 API 응답과 비교하세요.

```bash
cd src
uv sync --extra notebook
uv run pytest -q
uv run python report.py 2
uv run --extra notebook jupyter lab notebooks
```

## [Live notebooks](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/live.yml)

1. 저장소 Actions Secret `OPENAI_API_KEY`를 교체하세요. 키를 셀이나 실행 입력에 붙여 넣지 마세요.
2. Run workflow에서 main과 사례 번호를 선택하세요. preview는 무료이고 `live`는 과금됩니다.

실행된 노트북은 Actions 아티팩트로 14일간 보관됩니다. 공개 저장소이므로 공개 가능한 합성 데이터만 사용하세요. publish를 선택하면 완료된 유료 결과를 별도 results 브랜치에 게시합니다. 기본 CI는 키가 없어도 실행됩니다.

```bash
# Billable CLI example from src/
uv run python report.py 2 --mode live
```

gpt-6-luna · short context, USD / 1M tokens · input 0.10 · cache read 0.01 · 30m write 0.125 · output 0.50 · Batch × 0.5

[Pricing](https://developers.openai.com/api/docs/pricing) · 2026-12-29 · 토큰 사용량 기반 추정치이며 실제 청구액과 차이가 날 수 있습니다.

## 전체 실제 API 검증

[GitHub Actions](https://github.com/jyje/pilot-openai-prompt-caching/actions/workflows/live-verification.yml)에서 4개 사례를 실제 OpenAI API로 실행합니다. 실행 요약의 영구 보고서에서 전체 입력, 실제 응답, reasoning 요약 제공 여부, 판정 기준을 확인할 수 있습니다.

이전 실행은 [01번 오프라인 미리보기](https://github.com/jyje/pilot-openai-prompt-caching/actions/runs/52410137500)을 다뤘습니다. 전체 워크플로에서는 모든 사례를 같은 기록 형식으로 다시 실행합니다. [검증 방법](https://github.com/jyje/pilot-openai-llm/tree/main/verification)

### 실제 캐시 읽기·쓰기 결과 인용

표에는 실제 모델 출력과 API 계측값을 인용했습니다. 캐시 읽기 배열은 요청 순서대로 표시했습니다. [사례별 공개 기록](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52427673281-1)

| 사례 | 예제 질의와 실제 출력 | 실측 결과 |
|---|---|---|
| 01 담당 팀 조회 | `Return only the owner for service-002.` → `team-3` | 반복 요청의 캐시 읽기 `[0, 2252, 2252]`. |
| 02 라우팅 표 | `Return only the region for service-002.` → `zone-3` | 질문 먼저 `[0, 0, 0]`, 카탈로그 먼저 `[0, 2252, 2252]`. |
| 03 로그 보존 정책 | `Return only the retention for service-002.` → `3 days` | 122토큰 입력은 `[0, 0, 0]`, 2,264토큰 입력은 `[0, 2252, 2252]`를 읽었습니다. |
| 04 GPU 할당량 변경 | `Return only the quota for service-125.` → 수정 후 `32 GPUs` | 변경 직후 첫 요청에서 그대로인 접두사 **1,128**토큰을 읽고 변경된 접미사 **1,124**토큰을 썼습니다. |

**답은 맞았지만 캐시를 재사용하지 못한 경우.** 매번 바뀌는 질문을 앞에 두었을 때 service 002의 응답은 여전히 `zone-3`였지만, 세 요청 모두 캐시 읽기가 **0**이었습니다. 명시적 캐시 경계를 추가하기 전 최초 전체 CI도 네 사례 모두 읽기가 0이었습니다. [최초 캐시 미적중 기록](https://github.com/jyje/pilot-openai-prompt-caching/tree/verification/52426963591-1)

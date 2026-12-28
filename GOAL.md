# 서비스 담당 팀 조회 시 캐시 효과 측정

Measure cache reuse in service ownership lookups.

요청별 전체 응답 시간과 cached_tokens를 기록하세요. 캐시된 입력 비율은 캐시된 토큰 합계를 전체 입력 토큰 합계로 나눈 값입니다. 질문을 앞에 배치한 경우와 비교하세요.

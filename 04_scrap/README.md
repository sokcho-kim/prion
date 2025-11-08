# Web Scraping

CJD 연구를 위한 데이터 수집 자동화

## 수집 소스

### prion_registry/
- https://prionregistry.org/study-listing
- 전 세계 CJD 관련 임상시험 및 연구 정보

### pubmed/
- PubMed에서 CJD 관련 논문 메타데이터 수집
- 제목, 초록, 저자, 인용 정보

### clinical_trials_gov/
- https://clinicaltrials.gov
- CJD 임상시험 상세 정보

### protein_databases/
- UniProt, PDB 등에서 프리온 단백질 정보
- 단백질 구조, 서열 데이터

## 스크래퍼 작성 가이드

1. **윤리적 스크래핑**
   - robots.txt 준수
   - Rate limiting (요청 간 1초 이상 대기)
   - User-Agent 명시

2. **데이터 저장**
   - 원본 HTML/JSON 보존
   - 텍스트 추출본 별도 저장
   - 메타데이터 (수집 날짜, URL 등) 기록

3. **스크립트 네이밍**
   - `{source}_scraper.py` 형식
   - 각 스크립트는 독립적으로 실행 가능

## 실행 방법

```bash
./prion_registry/Scripts/python.exe 04_scrap/scrapers/prion_registry_scraper.py
```

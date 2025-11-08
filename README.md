# CJD AI Research Project

> AI를 활용한 크로이츠펠트-야콥병(CJD) 연구 프로젝트

## 프로젝트 소개

이 프로젝트는 AI 기술을 활용하여 CJD(Creutzfeldt-Jakob Disease) 연구에 기여하기 위한 초석을 다지는 레포지토리입니다.

**현재 상황**:
- AI/ML 개발 경험 보유
- 바이오/의료 도메인 지식 학습 중
- 치료법이 없는 희귀 난치성 질환에 기여하고자 함

**목표**:
- 도메인 지식을 체계적으로 학습
- AI 기술로 진단 및 예후 예측 개선
- CJD 연구 커뮤니티에 기여

## 핵심 연구 방향

### 1. Multi-Modal Diagnostic Fusion
MRI, EEG, CSF 등 이질적인 데이터를 융합하여 진단 정확도 향상

### 2. Low-Cost Predictor
고비용 검사의 필요성을 EEG/혈액만으로 예측하여 접근성 개선

### 3. Survival Estimator
환자별 예후 및 치료 반응성 예측으로 맞춤형 치료 지원

### 4. Image Analyzer
병리 이미지 자동 정량화로 연구 효율성 향상

## 프로젝트 구조

```
prion/
├── 01_domain_knowledge/    # 바이오/의료 지식 학습
├── 02_research/            # 논문 조사 및 연구 동향
├── 03_data/                # 데이터 관리 (미래)
├── 04_scrap/               # 웹 스크래핑 자료 수집
├── 05_notebooks/           # Jupyter Notebooks (미래)
├── 06_src/                 # 소스 코드 (미래)
├── 07_experiments/         # 실험 관리 (미래)
├── 08_models/              # 학습된 모델 (미래)
├── 09_evaluation/          # 평가 결과 (미래)
├── 10_docs/                # 문서화
├── 11_tests/               # 테스트 (미래)
└── 12_scripts/             # 자동화 스크립트 (미래)
```

## 시작하기

### 환경 설정

```bash
# Python 가상환경 생성 (uv 사용)
uv venv prion_registry

# Playwright 설치
uv pip install playwright --python prion_registry
./prion_registry/Scripts/python.exe -m playwright install chromium
```

### 데이터 수집

```bash
# Prion Registry 스크래핑
./prion_registry/Scripts/python.exe 04_scrap/scrapers/prion_registry_scraper.py
```

## 현재 진행 상황

### Phase 1: Foundation (진행 중)
- [x] 프로젝트 구조 설계
- [x] 초기 폴더 생성
- [x] Prion Registry 데이터 수집
- [ ] CJD 기초 개념 학습
- [ ] 핵심 논문 10편 요약
- [ ] 의학 용어집 작성

자세한 진행 상황은 `10_docs/journals/`를 참조하세요.

## 학습 로드맵

### 1-2개월: 도메인 지식 확립
- 프리온 생물학 기초
- 신경퇴행성 질환 이해
- MRI/EEG/CSF 검사법 학습
- 핵심 논문 10+ 편 요약

### 2-3개월: 데이터 파이프라인
- 공개 데이터셋 조사
- 데이터 전처리 파이프라인 구축
- 탐색적 데이터 분석 (EDA)

### 3-6개월: 베이스라인 모델
- Multi-Modal Fusion 프로토타입
- Low-Cost Predictor 베이스라인
- 실험 추적 시스템 구축

### 6-12개월: 고급 연구
- 생존 예측 모델
- 병리 이미지 분석
- 논문 작성 및 제출

## 기술 스택

**현재**:
- Python 3.13
- Playwright (웹 스크래핑)
- uv (가상환경 관리)

**예정**:
- PyTorch (딥러닝)
- Pandas, NumPy (데이터 처리)
- Jupyter Notebook (EDA)
- MONAI (의료 이미지 AI)
- MLflow (실험 추적)

## 참고 자료

- [Prion Registry](https://prionregistry.org/)
- [ClinicalTrials.gov](https://clinicaltrials.gov/)
- 프로젝트 구조 상세: `FINAL_STRUCTURE.md`
- 작업 일지: `10_docs/journals/`

## 기여

이 프로젝트는 개인 학습 및 연구 목적으로 시작되었으나, CJD 연구에 관심 있는 분들의 기여를 환영합니다.

## 라이선스

TBD

---

**Last Updated**: 2025-11-08

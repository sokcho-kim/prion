# CJD AI Research Repository - Final Structure

> AI 엔지니어링 능력 + 바이오 도메인 지식 습득을 위한 통합 구조

## 📁 최종 폴더 구조

```
prion/
│
├── README.md                                  # 프로젝트 소개, 목표, 로드맵
├── LICENSE
│
├── 01_domain_knowledge/                       # 🎓 바이오/의료 지식 학습 공간
│   ├── prion_biology/                         # 프리온 생물학 (PrPC -> PrPSc 변환)
│   │   ├── basics/                            # 기초 이론
│   │   ├── mechanisms/                        # 변환 메커니즘
│   │   └── notes.md                           # 학습 노트
│   ├── neurodegeneration/                     # 신경퇴행성 질환
│   │   ├── cjd_fundamentals/                  # CJD 기초
│   │   ├── comparative_analysis/              # AD, PD 등과 비교
│   │   └── pathology/                         # 병리학적 특징
│   ├── clinical_protocol/                     # 임상 프로토콜
│   │   ├── diagnosis_guidelines/              # 진단 가이드라인
│   │   ├── mri_eeg_csf/                       # MRI/EEG/CSF 검사법
│   │   └── biomarkers/                        # 바이오마커 이해
│   └── medical_terminology/                   # 의학 용어 정리
│       └── glossary.md
│
├── 02_research/                               # 📚 논문 및 연구 자료
│   ├── literature_review/                     # 문헌 조사
│   │   ├── papers_summary/                    # 논문 요약
│   │   │   ├── prion_registry_studies/        # Prion Registry 연구 분석
│   │   │   ├── multi_modal_fusion/            # 다중 모달리티 융합 논문
│   │   │   └── ai_applications/               # AI 적용 사례
│   │   ├── key_findings/                      # 주요 발견사항
│   │   └── references.bib                     # 참고문헌 관리
│   ├── clinical_trials/                       # 임상시험 분석
│   │   └── ongoing_studies/                   # 진행 중인 연구
│   └── hypotheses/                            # 연구 가설 및 아이디어
│       ├── diagnosis_uncertainty.md           # 진단 불확실성 문제
│       └── multi_modal_fusion.md              # 다중 모달 융합 아이디어
│
├── 03_data/                                   # 💾 데이터 관리
│   ├── raw/                                   # 원본 데이터 (수정 금지)
│   │   ├── clinical_trials/                   # 임상시험 데이터
│   │   ├── image_data/                        # MRI/EEG 이미지
│   │   │   ├── mri/
│   │   │   └── eeg/
│   │   ├── biomarker_data/                    # CSF/혈액 바이오마커
│   │   ├── survival_data/                     # 생존 곡线 데이터
│   │   └── papers/                            # 논문 원본 PDF
│   ├── processed/                             # 전처리된 데이터
│   │   ├── image_segmentation/                # 이미지 전처리
│   │   ├── biomarker_normalized/              # 바이오마커 정규화
│   │   └── survival_labeled/                  # 생존 데이터 라벨링
│   └── metadata/                              # 데이터 설명 및 메타정보
│       └── data_dictionary.md
│
├── 04_scrap/                                  # 🕷️ 웹 스크래핑 자료 수집
│   ├── prion_registry/                        # Prion Registry 스크랩
│   ├── pubmed/                                # PubMed 논문 정보
│   ├── clinical_trials_gov/                   # ClinicalTrials.gov
│   ├── protein_databases/                     # 단백질 데이터베이스
│   └── scrapers/                              # 스크래핑 스크립트
│       ├── prion_registry_scraper.py
│       └── pubmed_scraper.py
│
├── 05_notebooks/                              # 📓 Jupyter Notebooks
│   ├── exploratory/                           # 탐색적 데이터 분석 (EDA)
│   │   ├── 01_data_overview.ipynb
│   │   └── 02_biomarker_exploration.ipynb
│   ├── experiments/                           # 실험 및 프로토타이핑
│   │   ├── multi_modal_fusion_v1.ipynb
│   │   └── survival_prediction_baseline.ipynb
│   └── tutorials/                             # 학습용 튜토리얼
│       ├── protein_structure_basics.ipynb
│       └── medical_image_processing.ipynb
│
├── 06_src/                                    # 💻 소스 코드 (프로덕션)
│   ├── data_processing/                       # 데이터 전처리 파이프라인
│   │   ├── image_preprocessor.py              # MRI/EEG 전처리
│   │   ├── biomarker_processor.py             # 바이오마커 전처리
│   │   └── data_loader.py                     # 데이터 로더
│   ├── models/                                # AI 모델 구현
│   │   ├── diagnosis_predictor/               # 진단 예측 모델
│   │   │   ├── multi_modal_fusion.py          # MRI+EEG+CSF 융합
│   │   │   └── uncertainty_estimator.py       # 불확실성 추정
│   │   ├── survival_estimator/                # 예후 예측 모델
│   │   │   ├── survival_model.py              # 생존 기간 예측
│   │   │   └── treatment_response.py          # 치료 반응성 예측
│   │   ├── image_analyzer/                    # 이미지 분석 모델
│   │   │   ├── pathology_quantifier.py        # GFAP, Iba-1 정량화
│   │   │   └── segmentation.py                # 병변 분할
│   │   └── low_cost_predictor/                # 저비용 예측 모델
│   │       └── eeg_only_predictor.py          # EEG 기반 조기 예측
│   ├── features/                              # 특징 추출
│   │   ├── image_features.py
│   │   └── clinical_features.py
│   ├── utils/                                 # 유틸리티 함수
│   │   ├── data_utils.py
│   │   ├── metrics.py
│   │   └── logger.py
│   └── visualization/                         # 시각화 도구
│       ├── plot_utils.py
│       └── medical_viz.py
│
├── 07_experiments/                            # 🔬 실험 관리 및 추적
│   ├── configs/                               # 실험 설정 파일
│   │   └── baseline_config.yaml
│   ├── logs/                                  # 실험 로그
│   │   └── experiment_001/
│   ├── checkpoints/                           # 모델 체크포인트
│   │   └── diagnosis_predictor_v1/
│   └── results/                               # 실험 결과
│       └── metrics_summary.json
│
├── 08_models/                                 # 🎯 학습된 모델 저장소
│   ├── diagnosis_predictor/
│   │   └── best_model.pth
│   ├── survival_estimator/
│   └── image_analyzer/
│
├── 09_evaluation/                             # 📈 평가 및 분석 결과
│   ├── reports/                               # 상세 분석 보고서
│   │   ├── diagnosis_model_evaluation.md
│   │   └── clinical_interpretation.md
│   ├── visualizations/                        # 그래프 및 시각화
│   │   ├── performance_comparison/
│   │   └── clinical_insights/
│   └── metrics/                               # 성능 지표
│       └── model_performance.csv
│
├── 10_docs/                                   # 📖 문서화
│   ├── setup/                                 # 환경 설정 가이드
│   │   ├── installation.md
│   │   └── requirements.txt
│   ├── api/                                   # API 문서
│   ├── progress/                              # 진행 상황 기록
│   │   ├── learning_log.md                    # 학습 일지
│   │   └── weekly_updates/                    # 주간 업데이트
│   ├── roadmap.md                             # 프로젝트 로드맵
│   └── order/                                 # 기존 문서
│       └── with_gemini.md
│
├── 11_tests/                                  # ✅ 테스트 코드
│   ├── unit/                                  # 단위 테스트
│   │   ├── test_data_processing.py
│   │   └── test_models.py
│   └── integration/                           # 통합 테스트
│       └── test_pipeline.py
│
├── 12_scripts/                                # 🔧 자동화 스크립트
│   ├── data_collection/                       # 데이터 수집 자동화
│   │   └── auto_scrape.py
│   ├── preprocessing/                         # 전처리 자동화
│   │   └── batch_preprocess.py
│   └── training/                              # 학습 자동화
│       └── train_pipeline.py
│
├── prion_registry/                            # 🐍 Python 가상환경
│
├── requirements.txt                           # Python 패키지 의존성
├── .gitignore
└── .env.example                               # 환경변수 예시
```

## 🎯 핵심 설계 원칙

### 1. 도메인 지식 우선 (`01_domain_knowledge/`)
- AI 개발 전 바이오/의료 지식을 체계적으로 학습
- 프리온 생물학, 신경퇴행성 질환, 임상 프로토콜 순차 학습
- **학습 노트와 용어집으로 지식 축적**

### 2. 연구 중심 접근 (`02_research/`)
- Prion Registry, 논문 등에서 연구 동향 파악
- 진단 불확실성 문제 정의 및 분석
- AI 적용 가능한 지점 발굴 및 가설 수립

### 3. 데이터 엔지니어링 (`03_data/`, `04_scrap/`)
- 원본 데이터 보존 + 전처리 데이터 분리
- 다양한 소스에서 데이터 수집 (웹 스크래핑)
- MRI, EEG, CSF, 생존 데이터 등 체계적 관리

### 4. 구체적 AI 모델 개발 (`06_src/models/`)
- **Multi-Modal Diagnostic Fusion**: MRI+EEG+CSF 융합 진단
- **Survival Estimator**: 예후 및 치료 반응성 예측
- **Image Analyzer**: 병리 이미지 자동 정량화
- **Low-Cost Predictor**: EEG/혈액만으로 조기 예측

### 5. 실험 추적성 (`07_experiments/`)
- 모든 실험 설정, 로그, 체크포인트 기록
- 재현 가능한 연구 환경 구축
- MLOps 관점에서 모델 버전 관리

### 6. 임상적 해석 (`09_evaluation/`)
- AI 모델 성능 + 임상적 의미 해석
- 의료진이 이해할 수 있는 시각화
- 연구 보고서 및 결과 문서화

## 🚀 단계별 실행 계획

### Phase 1: Foundation (1-2개월)
**목표**: 도메인 지식 기초 확립

- [ ] `01_domain_knowledge/prion_biology/` - 프리온 기초 학습
- [ ] `01_domain_knowledge/clinical_protocol/` - MRI/EEG/CSF 검사법 이해
- [ ] `02_research/literature_review/` - 핵심 논문 10편 요약
- [ ] `04_scrap/prion_registry/` - Prion Registry 데이터 수집

**결과물**:
- 도메인 지식 노트 (`notes.md`)
- 용어집 (`glossary.md`)
- 논문 요약 10편
- Prion Registry 스크랩 데이터

### Phase 2: Data Pipeline (2-3개월)
**목표**: 데이터 수집 및 전처리 파이프라인 구축

- [ ] `03_data/raw/` - 공개 데이터셋 조사 및 수집
- [ ] `06_src/data_processing/` - 전처리 파이프라인 구현
- [ ] `05_notebooks/exploratory/` - EDA 수행
- [ ] `12_scripts/preprocessing/` - 자동화 스크립트

**결과물**:
- 전처리된 데이터셋
- 데이터 딕셔너리
- EDA 보고서

### Phase 3: Baseline Models (3-4개월)
**목표**: 베이스라인 AI 모델 구축

- [ ] `06_src/models/diagnosis_predictor/` - Multi-Modal Fusion 베이스라인
- [ ] `06_src/models/low_cost_predictor/` - EEG 기반 예측 모델
- [ ] `07_experiments/` - 실험 추적 시스템 구축
- [ ] `09_evaluation/reports/` - 평가 보고서 작성

**결과물**:
- 2-3개 베이스라인 모델
- 성능 평가 보고서
- 연구 중간 발표 자료

### Phase 4: Advanced Research (진행 중)
**목표**: 논문 수준 연구 및 기여

- [ ] `06_src/models/survival_estimator/` - 생존 예측 고도화
- [ ] `06_src/models/image_analyzer/` - 병리 이미지 분석
- [ ] `02_research/hypotheses/` - 새로운 연구 가설 도출
- [ ] `09_evaluation/` - 임상적 해석 및 인사이트

**결과물**:
- 연구 포트폴리오
- 학회 논문 제출
- 오픈소스 기여

## 💡 핵심 연구 방향 (Gemini 제안 반영)

### 1. 진단 불확실성 해소
**문제**: MRI/EEG 양성 vs CSF 음성 충돌
**솔루션**: Multi-Modal Diagnostic Fusion Model
**위치**: `06_src/models/diagnosis_predictor/multi_modal_fusion.py`

### 2. 저비용 조기 예측
**문제**: 고비용 MRI/CSF 검사의 접근성 문제
**솔루션**: EEG/혈액만으로 CJD 조기 예측
**위치**: `06_src/models/low_cost_predictor/`

### 3. 치료 반응성 예측
**문제**: 환자별 치료 효과 예측 불가능
**솔루션**: 환자 아형별 맞춤형 치료 추천 시스템
**위치**: `06_src/models/survival_estimator/treatment_response.py`

### 4. 병리 이미지 자동 정량화
**문제**: GFAP, Iba-1 수동 계수의 비효율성
**솔루션**: 컴퓨터 비전 기반 자동 정량화
**위치**: `06_src/models/image_analyzer/pathology_quantifier.py`

## 📊 성공 지표

1. **학술적 성과**
   - 도메인 지식 노트 100+ 페이지
   - 논문 요약 50+ 편
   - 학회 논문 1편 제출

2. **기술적 성과**
   - 베이스라인 모델 3개 이상 구축
   - 재현 가능한 실험 환경 구축
   - 오픈소스 코드 공개

3. **연구 성과**
   - 연구 프로젝트 완료
   - 연구 포트폴리오 구축
   - CJD 연구 커뮤니티 기여

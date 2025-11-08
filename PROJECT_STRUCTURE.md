# CJD Research Project Structure

## Recommended Folder Structure

```
prion/
│
├── README.md                          # 프로젝트 소개 및 목표
│
├── data/                              # 데이터 관리
│   ├── raw/                           # 원본 데이터 (수정 금지)
│   │   ├── clinical_trials/           # 임상시험 데이터
│   │   ├── papers/                    # 논문 원본 (PDF, etc)
│   │   └── public_datasets/           # 공개 데이터셋
│   ├── processed/                     # 전처리된 데이터
│   └── metadata/                      # 데이터 설명 및 메타정보
│
├── scrap/                             # 웹 스크래핑 자료 수집
│   ├── prion_registry/                # Prion Registry 스크랩 데이터
│   ├── pubmed/                        # PubMed 논문 정보
│   ├── clinical_trials/               # ClinicalTrials.gov 데이터
│   └── scrapers/                      # 스크래핑 스크립트
│       └── scraper.py
│
├── research/                          # 연구 및 학습 자료
│   ├── literature_review/             # 문헌 조사
│   │   ├── papers_summary/            # 논문 요약 정리
│   │   ├── key_findings/              # 주요 발견사항
│   │   └── references.bib             # 참고문헌 관리
│   ├── domain_knowledge/              # 도메인 지식 학습
│   │   ├── cjd_basics/                # CJD 기초 지식
│   │   ├── prion_biology/             # 프리온 생물학
│   │   ├── neuroscience/              # 신경과학 기초
│   │   └── medical_terminology/       # 의학 용어 정리
│   └── hypotheses/                    # 연구 가설 및 아이디어
│
├── notebooks/                         # Jupyter Notebooks
│   ├── exploratory/                   # 탐색적 데이터 분석 (EDA)
│   ├── experiments/                   # 실험 및 프로토타이핑
│   └── tutorials/                     # 학습용 튜토리얼 노트북
│
├── src/                               # 소스 코드
│   ├── data_processing/               # 데이터 전처리
│   ├── models/                        # AI 모델 구현
│   │   ├── protein_structure/         # 단백질 구조 분석
│   │   ├── sequence_analysis/         # 시퀀스 분석
│   │   ├── drug_discovery/            # 약물 발견
│   │   └── predictive/                # 예측 모델
│   ├── utils/                         # 유틸리티 함수
│   └── visualization/                 # 시각화 도구
│
├── experiments/                       # 실험 결과 및 로그
│   ├── experiment_logs/               # 실험 기록
│   ├── model_checkpoints/             # 모델 체크포인트
│   └── results/                       # 실험 결과
│
├── analysis/                          # 분석 결과 및 인사이트
│   ├── reports/                       # 분석 보고서
│   ├── figures/                       # 그래프 및 시각화
│   └── insights/                      # 주요 인사이트 정리
│
├── models/                            # 학습된 모델 저장
│   └── trained/                       # 학습 완료 모델
│
├── docs/                              # 문서화
│   ├── setup/                         # 환경 설정 가이드
│   ├── api/                           # API 문서
│   ├── progress/                      # 진행 상황 기록
│   │   └── learning_log.md            # 학습 일지
│   └── roadmap.md                     # 프로젝트 로드맵
│
├── tests/                             # 테스트 코드
│   ├── unit/                          # 단위 테스트
│   └── integration/                   # 통합 테스트
│
├── scripts/                           # 자동화 스크립트
│   ├── data_collection/               # 데이터 수집 자동화
│   └── preprocessing/                 # 전처리 자동화
│
├── prion_registry/                    # Python 가상환경
│
├── requirements.txt                   # Python 패키지 의존성
├── .gitignore                         # Git 제외 파일
└── LICENSE                            # 라이선스

```

## Key Directories Explanation

### 1. **data/** - 데이터 관리의 핵심
- 원본 데이터는 절대 수정하지 않고 보존
- 전처리된 데이터는 별도 관리
- 버전 관리 및 메타데이터 유지

### 2. **research/** - 학습과 연구의 중심
- 도메인 지식을 체계적으로 학습하고 정리
- 논문을 읽고 요약하며 지식 축적
- 연구 아이디어와 가설을 문서화

### 3. **notebooks/** - 실험과 학습의 놀이터
- 빠른 프로토타이핑과 아이디어 검증
- 데이터 탐색 및 시각화
- 튜토리얼을 통한 기술 학습

### 4. **src/** - 프로덕션 코드
- 재사용 가능한 코드 모듈화
- AI 모델 구현
- 데이터 파이프라인 구축

### 5. **experiments/** - 재현 가능한 연구
- 모든 실험 기록 및 추적
- 모델 버전 관리
- 결과 재현성 확보

### 6. **docs/** - 지식과 진행사항 기록
- 학습 일지로 성장 과정 추적
- 프로젝트 로드맵으로 방향성 유지
- 환경 설정 등 재현성 확보

## Recommended Next Steps

1. **Phase 1: Foundation (1-2 months)**
   - CJD 및 프리온 질환 기초 학습
   - 관련 논문 수집 및 요약
   - 공개 데이터셋 조사

2. **Phase 2: Data Collection (2-3 months)**
   - 다양한 소스에서 데이터 수집
   - 데이터 전처리 파이프라인 구축
   - 데이터 품질 검증

3. **Phase 3: Initial Analysis (3-4 months)**
   - 탐색적 데이터 분석
   - 기존 AI 모델 조사 및 재현
   - 베이스라인 모델 구축

4. **Phase 4: AI Integration (Ongoing)**
   - 특정 문제에 AI 적용
   - 실험 및 개선
   - 결과 분석 및 인사이트 도출

## Potential AI Applications

1. **Protein Structure Prediction**
   - AlphaFold 등을 활용한 프리온 단백질 구조 분석

2. **Drug Discovery**
   - 잠재적 치료제 후보 발굴
   - 분자 생성 모델 활용

3. **Biomarker Discovery**
   - 조기 진단을 위한 바이오마커 발견
   - 패턴 인식 및 분류

4. **Clinical Data Analysis**
   - 환자 데이터 분석
   - 예후 예측 모델

5. **Literature Mining**
   - NLP를 활용한 논문 분석
   - 지식 그래프 구축

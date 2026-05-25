# 🎣 ASC Phishing Detection

**숭실대학교 ASC 소모임 / 5조 / 피싱 사이트 자동 판별 시스템**

URL 구조 · 도메인 정보 · 웹페이지 콘텐츠를 분석하는 머신러닝 모델로
피싱 사이트를 실시간 판별하는 시스템을 개발합니다.

---

## 📌 프로젝트 개요

| 항목 | 내용 |
|------|------|
| **목표** | 블랙리스트 미등록 신규 피싱 URL도 탐지 가능한 ML 기반 분류기 |
| **분야** | 보안 / AI·머신러닝 |
| **기간** | 16주 (Phase 0 → Phase 6) |
| **결과물** | Streamlit 웹 데모 + 모델 + 분석 노트북 |

---

## 🗂 프로젝트 구조

```
asc-phishing-detection/
├── data/                    # 데이터 (gitignore - 로컬에만 존재)
│   ├── raw/                 # 원본 데이터셋
│   ├── processed/           # 전처리된 데이터
│   └── external/            # 외부 참조 데이터
├── notebooks/               # Jupyter 노트북 (분석/실험용)
│   ├── 01_eda/              # 탐색적 데이터 분석
│   ├── 02_features/         # 피처 엔지니어링 실험
│   └── 03_modeling/         # 모델 학습/비교
├── src/                     # 재사용 가능한 소스코드
│   ├── data/                # 데이터 로딩/전처리
│   ├── features/            # 피처 추출 함수
│   ├── models/              # 모델 정의/학습/평가
│   └── utils/               # 공용 유틸리티
├── scripts/                 # 실행 스크립트
│   └── download_datasets.py # 데이터셋 자동 다운로드
├── configs/                 # 설정 파일 (하이퍼파라미터 등)
├── demo/                    # Streamlit 웹 데모
├── models/                  # 학습된 모델 (gitignore)
├── tests/                   # 단위 테스트
└── docs/                    # 추가 문서
```

---

## 🚀 빠른 시작

### 1. 레포 클론

```bash
git clone https://github.com/xxxodms88/asc-phishing-detection.git
cd asc-phishing-detection
```

### 2. 가상환경 설정

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. 환경변수 설정

```bash
cp .env.example .env
# .env 파일을 열어서 API 키 입력
```

### 4. 데이터셋 다운로드

```bash
python scripts/download_datasets.py
```

> ⚠️ PhiUSIIL과 Mendeley는 수동 다운로드가 필요할 수 있습니다.
> 스크립트가 안내 메시지를 출력해줍니다.

### 5. 실행

```bash
# 노트북 실행
jupyter notebook notebooks/

# 웹 데모 실행 (Phase 6 이후)
streamlit run demo/app.py
```

---

## 📅 개발 일정 (Phase별)

| Phase | 기간 | 내용 | 상태 |
|-------|------|------|------|
| Phase 0 | 1~2주차 | 팀 역할 분배, 개발환경, GitHub 협업 구성 | ✅ 완료 |
| Phase 1 | 2~4주차 | URL/DNS/WHOIS/SSL 보안 기초 학습 | 🟡 진행 중 |
| Phase 2 | 4~6주차 | 데이터 수집 및 EDA | 🟡 진행 중 |
| Phase 3 | 6~9주차 | 피처 엔지니어링 | ⏳ 예정 |
| Phase 4 | 9~12주차 | 모델 학습 (RF, XGBoost, LSTM) | ⏳ 예정 |
| Phase 5 | 12~14주차 | WHOIS/VirusTotal API 연동, 콘텐츠 분석 | ⏳ 예정 |
| Phase 6 | 14~16주차 | Streamlit 웹 데모 + 최종 발표 | ⏳ 예정 |

---

## 📊 사용 데이터셋

| 데이터셋 | 용도 | 라이선스 | 비고 |
|----------|------|----------|------|
| [PhiUSIIL](https://www.kaggle.com/datasets/ndarvind/phiusiil-phishing-url-dataset) | 메인 학습 데이터 | **CC BY-NC-SA 4.0** | ⚠️ 비상업적 용도만 / label 반전 주의 |
| [Tranco Top 1M](https://tranco-list.eu/) | 정상 도메인 검증 | 학술용 무료 | 매일 갱신 |
| [Mendeley Phishing](https://data.mendeley.com/datasets/72ptz43s9v/1) | 교차 검증 | CC BY 4.0 | 수동 다운로드 |
| [PhishTank](https://phishtank.org/) | 실시간 피싱 URL | 무료 (API 키 권장) | 일 갱신 |
| [OpenPhish](https://openphish.com/feed.txt) | 커뮤니티 피드 | 무료 | 5분 단위 갱신 |

> **⚠️ 보안 주의사항**
> - 실제 피싱 URL은 브라우저로 절대 직접 방문하지 말 것
> - 콘텐츠 분석은 반드시 가상환경(VM) 또는 격리된 컨테이너에서 수행
> - 학습된 모델 파일은 git에 commit하지 말 것

---

## 🛠 기술 스택

- **언어**: Python 3.9+
- **데이터 처리**: pandas, numpy
- **머신러닝**: scikit-learn, XGBoost
- **웹 크롤링**: requests, BeautifulSoup, Selenium
- **도메인 분석**: python-whois, dnspython
- **시각화**: matplotlib, seaborn
- **서비스화**: Streamlit
- **협업**: GitHub (GitHub Flow)

---

## 👥 팀 구성

| 역할 | 담당자 | 주요 업무 |
|------|--------|-----------|
| 팀장 / PM | _TBD_ | 일정 관리, 통합 |
| 데이터 총괄 | _TBD_ | 수집·전처리·EDA |
| 피처 엔지니어링 | _TBD_ | URL/도메인/콘텐츠 피처 설계 |
| 모델 개발 | _TBD_ | 학습·튜닝·평가 |
| 서비스 구현 | _TBD_ | Streamlit 데모 |

---

## 📚 협업 가이드

상세한 협업 규칙은 [`docs/CONTRIBUTING.md`](docs/CONTRIBUTING.md)를 참고하세요.

- **브랜치 전략**: GitHub Flow (main + feature 브랜치)
- **커밋 컨벤션**: [Conventional Commits](https://www.conventionalcommits.org/ko/v1.0.0/)
- **PR 규칙**: 최소 1명 리뷰 후 머지

---

## 📄 라이선스

본 프로젝트의 코드는 MIT 라이선스를 따릅니다.
단, 사용한 데이터셋(특히 **PhiUSIIL: CC BY-NC-SA 4.0**)의 라이선스를 별도로 준수해야 합니다.

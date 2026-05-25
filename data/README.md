# 📊 Data Directory

이 폴더는 **로컬 전용**이며, git에 push되지 않습니다.

## 폴더 구조

```
data/
├── raw/          # 원본 데이터셋 (다운로드된 그대로)
├── processed/    # 전처리된 데이터 (피처 추출 후, parquet 권장)
└── external/     # 외부 참조 데이터 (TLD 리스트 등)
```

## 데이터 다운로드

프로젝트 루트에서 실행:

```bash
python scripts/download_datasets.py
```

자세한 옵션은 [`scripts/download_datasets.py`](../scripts/download_datasets.py) 참고.

## 데이터셋별 안내

### 🔵 Tranco Top 1M (정상 도메인)
- 파일: `raw/tranco_top1m.csv.zip`
- 컬럼: `rank, domain`
- 사용: `pd.read_csv(path, compression='zip', names=['rank','domain'])`

### 🔴 PhiUSIIL (메인 학습용)
- 파일: `raw/phiusiil_phishing_url.csv`
- **⚠️ 레이블 컨벤션 주의**: `label=1` → 정상, `label=0` → 피싱 (반대!)
- 라이선스: CC BY-NC-SA 4.0 (비상업적 용도만)
- 데이터 누수 위험 있어 Tranco/Mendeley로 교차검증 필요

### 🔴 PhishTank (실시간 피싱 URL)
- 파일: `raw/phishtank_online_valid.csv`
- 매일 갱신
- ⚠️ 실제 피싱 URL이므로 브라우저로 절대 열지 말 것

### 🔴 OpenPhish Community Feed
- 파일: `raw/openphish_feed.txt`
- 한 줄에 URL 하나씩
- 5분 단위 갱신

### 🔴 Mendeley Phishing
- 파일: `raw/mendeley_phishing.zip`
- 수동 다운로드 필요: https://data.mendeley.com/datasets/72ptz43s9v/1

## 보안 주의사항

- 🚫 **실제 피싱 URL을 절대 브라우저로 열지 말 것**
- 🚫 **이 폴더의 파일을 git에 commit하지 말 것** (`.gitignore`로 차단되어 있음)
- ✅ 콘텐츠 크롤링은 반드시 VM/Docker 등 격리 환경에서 수행

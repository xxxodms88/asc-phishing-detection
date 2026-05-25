"""
피싱 탐지 프로젝트 데이터셋 자동 다운로드 스크립트
====================================================

사용법:
    python scripts/download_datasets.py              # 전체 다운로드
    python scripts/download_datasets.py --only phishtank openphish  # 특정 데이터셋만
    python scripts/download_datasets.py --skip phiusiil             # 특정 데이터셋 제외

데이터셋 목록:
    1. PhiUSIIL    - Kaggle (수동 다운로드 안내, 로그인 필요)
    2. Tranco      - 정상 도메인 Top 1M
    3. Mendeley    - 피싱 URL 데이터셋
    4. PhishTank   - 실시간 피싱 URL 피드
    5. OpenPhish   - 커뮤니티 피싱 URL 피드

주의사항:
    - PhiUSIIL: CC BY-NC-SA 4.0 (비상업적 용도만)
    - PhiUSIIL: label=1이 정상, label=0이 피싱 (반대 컨벤션 주의!)
    - PhishTank/OpenPhish: 실제 피싱 URL이므로 절대 클릭/방문 금지
"""

import argparse
import sys
from pathlib import Path
from urllib.request import urlretrieve
from urllib.error import URLError

# 프로젝트 루트 경로
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"


# =============================================================================
# 데이터셋별 다운로드 함수
# =============================================================================

def download_tranco(target_dir: Path) -> bool:
    """Tranco Top 1M - 정상 도메인 리스트"""
    print("\n📥 [1/5] Tranco Top 1M 다운로드 중...")
    url = "https://tranco-list.eu/top-1m.csv.zip"
    out = target_dir / "tranco_top1m.csv.zip"
    try:
        urlretrieve(url, out)
        print(f"   ✅ 저장: {out} ({out.stat().st_size / 1e6:.1f} MB)")
        print(f"   ℹ️  사용법: pd.read_csv(out, compression='zip', names=['rank','domain'])")
        return True
    except URLError as e:
        print(f"   ❌ 다운로드 실패: {e}")
        return False


def download_openphish(target_dir: Path) -> bool:
    """OpenPhish Community Feed - 무료 피싱 URL 피드"""
    print("\n📥 [2/5] OpenPhish Community Feed 다운로드 중...")
    url = "https://openphish.com/feed.txt"
    out = target_dir / "openphish_feed.txt"
    try:
        urlretrieve(url, out)
        line_count = sum(1 for _ in open(out, encoding="utf-8"))
        print(f"   ✅ 저장: {out} ({line_count}개 URL)")
        print(f"   ⚠️  실제 피싱 URL입니다. 절대 브라우저로 열지 마세요!")
        return True
    except URLError as e:
        print(f"   ❌ 다운로드 실패: {e}")
        return False


def download_phishtank(target_dir: Path) -> bool:
    """PhishTank online-valid.csv - 검증된 피싱 URL"""
    print("\n📥 [3/5] PhishTank online-valid.csv 다운로드 중...")
    # PhishTank는 익명 다운로드시 rate limit 있음. API 키 받으면 더 안정적
    url = "http://data.phishtank.com/data/online-valid.csv"
    out = target_dir / "phishtank_online_valid.csv"
    try:
        urlretrieve(url, out)
        print(f"   ✅ 저장: {out} ({out.stat().st_size / 1e6:.1f} MB)")
        print(f"   ⚠️  실제 피싱 URL입니다. 절대 브라우저로 열지 마세요!")
        return True
    except URLError as e:
        print(f"   ❌ 다운로드 실패: {e}")
        print(f"   💡 PhishTank는 가끔 익명 접근을 차단합니다.")
        print(f"      https://phishtank.org/api_register.php 에서 API 키 발급 후")
        print(f"      URL을 https://data.phishtank.com/data/{{API_KEY}}/online-valid.csv 로 변경하세요.")
        return False


def download_mendeley(target_dir: Path) -> bool:
    """Mendeley Phishing URL Dataset"""
    print("\n📥 [4/5] Mendeley Phishing URL Dataset 다운로드 중...")
    print("   ⚠️  Mendeley는 직접 다운로드 링크가 없어 수동 다운로드가 필요합니다.")
    print("   📎 https://data.mendeley.com/datasets/72ptz43s9v/1")
    print("   👉 위 링크에서 zip을 받아 data/raw/mendeley_phishing.zip 으로 저장하세요.")
    target_file = target_dir / "mendeley_phishing.zip"
    if target_file.exists():
        print(f"   ✅ 이미 존재함: {target_file}")
        return True
    return False


def download_phiusiil(target_dir: Path) -> bool:
    """PhiUSIIL - Kaggle API 또는 수동 다운로드"""
    print("\n📥 [5/5] PhiUSIIL Phishing URL Dataset 다운로드 중...")
    target_file = target_dir / "phiusiil_phishing_url.csv"
    if target_file.exists():
        print(f"   ✅ 이미 존재함: {target_file}")
        return True

    # Kaggle API 시도
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
        api = KaggleApi()
        api.authenticate()
        api.dataset_download_files(
            "ndarvind/phiusiil-phishing-url-dataset",
            path=str(target_dir),
            unzip=True,
        )
        print(f"   ✅ Kaggle API로 다운로드 완료: {target_dir}")
        print(f"   ⚠️  라이선스: CC BY-NC-SA 4.0 (비상업적 용도만)")
        print(f"   ⚠️  레이블 컨벤션: label=1 → 정상, label=0 → 피싱 (반대!)")
        return True
    except ImportError:
        print("   ⚠️  kaggle 패키지가 설치되어 있지 않습니다: pip install kaggle")
    except Exception as e:
        print(f"   ⚠️  Kaggle API 인증 실패: {e}")

    print("   💡 수동 다운로드 방법:")
    print("      1. https://www.kaggle.com/datasets/ndarvind/phiusiil-phishing-url-dataset")
    print("      2. 'Download' 버튼 클릭 (Kaggle 로그인 필요)")
    print(f"      3. 압축 해제 후 csv를 {target_file} 로 저장")
    return False


# =============================================================================
# 메인 실행 로직
# =============================================================================

DATASETS = {
    "tranco": download_tranco,
    "openphish": download_openphish,
    "phishtank": download_phishtank,
    "mendeley": download_mendeley,
    "phiusiil": download_phiusiil,
}


def main():
    parser = argparse.ArgumentParser(description="피싱 탐지 프로젝트 데이터셋 다운로드")
    parser.add_argument(
        "--only", nargs="+", choices=list(DATASETS.keys()),
        help="지정한 데이터셋만 다운로드",
    )
    parser.add_argument(
        "--skip", nargs="+", choices=list(DATASETS.keys()), default=[],
        help="지정한 데이터셋은 건너뛰기",
    )
    args = parser.parse_args()

    # 다운로드 폴더 준비
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    print(f"📁 다운로드 위치: {RAW_DIR}")

    # 다운로드할 데이터셋 결정
    targets = args.only if args.only else list(DATASETS.keys())
    targets = [t for t in targets if t not in args.skip]

    # 실행
    results = {}
    for name in targets:
        results[name] = DATASETS[name](RAW_DIR)

    # 결과 요약
    print("\n" + "=" * 60)
    print("📊 다운로드 결과 요약")
    print("=" * 60)
    for name, success in results.items():
        status = "✅ 성공" if success else "❌ 실패 / 수동 필요"
        print(f"   {status}  {name}")
    print()

    failed = [n for n, ok in results.items() if not ok]
    if failed:
        print(f"⚠️  실패한 데이터셋: {', '.join(failed)}")
        print("   위 안내를 참고해서 수동으로 다운로드해주세요.")
        sys.exit(1)
    else:
        print("🎉 모든 데이터셋 다운로드 완료!")


if __name__ == "__main__":
    main()

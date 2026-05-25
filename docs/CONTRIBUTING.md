# 🤝 협업 가이드 (Contributing Guide)

ASC 5조 팀원 모두가 동일한 방식으로 협업하기 위한 규칙입니다.

---

## 🌳 브랜치 전략 (GitHub Flow)

```
main (항상 동작 가능한 안정 버전)
  ├── feature/data-loader        ← 새 기능 개발
  ├── feature/url-features
  ├── fix/whois-timeout          ← 버그 수정
  └── docs/update-readme         ← 문서 수정
```

### 규칙

1. **`main` 브랜치에 직접 push 금지** — 반드시 PR을 통해 머지
2. **새 작업은 항상 `main`에서 분기**
   ```bash
   git checkout main
   git pull origin main
   git checkout -b feature/내가-할-작업명
   ```
3. **브랜치명 규칙**: `<type>/<짧은-설명>`
   - `feature/` — 새 기능
   - `fix/` — 버그 수정
   - `docs/` — 문서 수정
   - `refactor/` — 리팩토링
   - `experiment/` — 실험 (모델/피처)

---

## ✍️ 커밋 메시지 규칙 (Conventional Commits)

```
<type>: <짧은 설명> (50자 이내)

[선택] 상세 설명 (필요시)
```

### Type 종류

| Type | 설명 | 예시 |
|------|------|------|
| `feat` | 새 기능 추가 | `feat: URL 길이 피처 추출 함수 추가` |
| `fix` | 버그 수정 | `fix: WHOIS 타임아웃 처리 누락 수정` |
| `docs` | 문서 변경 | `docs: README에 데이터셋 다운로드 안내 추가` |
| `refactor` | 코드 리팩토링 | `refactor: 피처 추출 로직 클래스로 분리` |
| `test` | 테스트 추가/수정 | `test: URL 파싱 단위 테스트 추가` |
| `chore` | 빌드/설정/잡일 | `chore: requirements.txt 업데이트` |
| `experiment` | 실험 노트북 | `experiment: XGBoost 하이퍼파라미터 튜닝` |

### 좋은 예 ✅
```
feat: 도메인 나이 피처 추출 함수 추가

python-whois 라이브러리로 도메인 등록일을 가져와서
현재일과의 차이를 일 단위로 반환하는 함수를 구현했습니다.
타임아웃은 5초로 설정.
```

### 나쁜 예 ❌
```
수정함
ㄱㄱ
update
fix bug
```

---

## 🔀 Pull Request (PR) 규칙

### PR 만들기 전 체크리스트

- [ ] `main` 브랜치의 최신 변경사항을 내 브랜치에 반영했는가?
  ```bash
  git checkout main && git pull
  git checkout feature/my-branch
  git merge main
  ```
- [ ] 코드가 로컬에서 정상 동작하는가?
- [ ] 노트북을 commit한다면 출력 셀을 정리했는가? (`Cell → All Output → Clear`)
- [ ] 데이터 파일이나 API 키가 실수로 포함되지 않았는가?

### PR 제목 형식

커밋 메시지와 동일한 형식으로:
```
feat: 도메인 나이 피처 추출 함수 추가
```

### PR 본문 템플릿

```markdown
## 📌 작업 내용
- 무엇을 했는지 bullet point로

## 🎯 관련 이슈
- closes #이슈번호

## ✅ 체크리스트
- [ ] 로컬에서 테스트 완료
- [ ] 노트북 출력 정리 완료
- [ ] 민감한 정보 없음 확인

## 📸 스크린샷 (선택)
```

### 리뷰 & 머지 규칙

1. **최소 1명의 팀원 approval** 필요
2. **리뷰어**가 머지 — 작성자가 직접 머지 X
3. 머지 방식: **Squash and merge** (커밋 깔끔하게 유지)
4. 머지 후 **브랜치 삭제**

---

## 🔥 작업 흐름 한눈에

```bash
# 1. 최신 main 받기
git checkout main
git pull origin main

# 2. 새 브랜치 만들기
git checkout -b feature/url-length-feature

# 3. 작업하고 커밋
git add src/features/url_features.py
git commit -m "feat: URL 길이 피처 추출 함수 추가"

# 4. push
git push origin feature/url-length-feature

# 5. GitHub에서 PR 생성

# 6. 리뷰 → approval → 머지

# 7. 로컬 정리
git checkout main
git pull origin main
git branch -d feature/url-length-feature
```

---

## 🚨 절대 하면 안 되는 것

1. ❌ **API 키, 비밀번호를 코드에 직접 넣기** → `.env` 사용
2. ❌ **데이터 파일을 push** → `data/` 폴더는 `.gitignore`로 차단됨
3. ❌ **학습된 모델 파일(`*.pkl`)을 push** → `models/` 폴더 사용
4. ❌ **실제 피싱 URL을 브라우저로 직접 열기** → VM/샌드박스 사용
5. ❌ **`main`에 직접 commit하거나 force push**
6. ❌ **남의 PR을 본인이 머지**

---

## 🆘 도움이 필요할 때

- **Git 충돌 발생** → 팀 단톡에 바로 공유, 함께 해결
- **데이터 다운로드 실패** → `scripts/download_datasets.py`의 안내 메시지 확인
- **모르는 게 있을 때** → Issues에 질문 등록 (`question` 라벨)

---

## 📚 참고 자료

- [Conventional Commits](https://www.conventionalcommits.org/ko/v1.0.0/)
- [GitHub Flow 공식 가이드](https://docs.github.com/ko/get-started/quickstart/github-flow)
- [Pro Git 책 (한글)](https://git-scm.com/book/ko/v2)

# Release Evidence Kit — Lite (free)

**Before merging AI-generated code, check what was actually verified.**

Your coding agent says "done, tests pass." Sometimes that's true.
Sometimes the tests were skipped, the failing check was quietly
disabled, a database migration got the same verification as a typo
fix, or unrelated pre-existing work rode along in the diff. The agent
sounds equally confident in all four cases.

This lite repo is the free starting point:

- **[CHECKLIST.md](CHECKLIST.md)** — a copy-paste release checklist
  that demands evidence (command, exit code, scope) instead of vibes.
- **[fixtures/check_claim.py](fixtures/check_claim.py)** — a runnable
  demo: an "agent" breaks the code, skips the check, and claims
  completion; the script runs the real command and prints the actual
  exit code next to the claim.
- **[docs/sample-evidence-report.md](docs/sample-evidence-report.md)**
  — what a full evidence report looks like when a migration tries to
  merge without a rehearsal.

```bash
python3 fixtures/check_claim.py
```

Requires Python 3.9+ and git. No dependencies, no network.

## The full kit

The paid [**Release Evidence Kit**](https://oploworks.gumroad.com/l/omzqvx)
($39, one-time) automates the checklist: risk-tier classification (LIGHT / STANDARD / FULL) so a
migration never gets typo-level verification, changed-file scope
checking against a pre-task snapshot, test-skip/bypass marker
scanning, a report generator (Markdown + JSON) that says COMPLETE
only when every required check actually ran and passed, plus GitHub
Actions and pre-commit templates and EN/KR setup guides.

It runs anywhere Python 3.9+ and git run — you, a teammate, or CI —
and does not depend on a model obeying a prompt or on any agent's
local hooks.

Honest limits: it proves the configured checks ran with the recorded
exit codes on the recorded scope. It does not prove absence of bugs
or security issues, and it can't judge whether your tests are good.

By Oplo Works. Lite repo: MIT licensed.

---

## 한국어

**AI가 만든 코드를 머지하기 전에, 실제로 검증된 게 뭔지 확인하세요.**

코딩 에이전트가 "다 됐습니다, 테스트 통과했습니다"라고 말합니다.
사실일 때도 있지만, 테스트가 스킵됐거나, 실패하는 체크가 조용히
꺼졌거나, DB 마이그레이션이 오타 수정 수준의 검증을 받았거나,
무관한 기존 작업이 diff에 섞여 있을 때도 있습니다. 네 경우 모두
에이전트는 똑같이 자신 있게 말합니다.

이 무료 라이트 저장소에는 다음이 들어 있습니다.

- **[CHECKLIST.md](CHECKLIST.md)** — 감이 아니라 증거(명령, 종료
  코드, 범위)를 요구하는 복사-붙여넣기용 릴리스 체크리스트.
- **[fixtures/check_claim.py](fixtures/check_claim.py)** — 실행 가능한
  데모. "에이전트"가 코드를 깨고 체크를 스킵한 뒤 완료를 주장하면,
  스크립트가 실제 명령을 실행해 주장 옆에 진짜 종료 코드를 찍습니다.
- **[docs/sample-evidence-report.md](docs/sample-evidence-report.md)**
  — 리허설 없이 머지하려는 마이그레이션에 대한 전체 증거 보고서 예시.

```bash
python3 fixtures/check_claim.py
```

Python 3.9+와 git만 필요합니다. 의존성 없음, 네트워크 없음.

### 전체 키트

유료 [**Release Evidence Kit**](https://oploworks.gumroad.com/l/omzqvx)($39, 일회성)는 체크리스트를 자동화합니다.
위험도 분류(LIGHT / STANDARD / FULL)로 마이그레이션이 오타 수준
검증을 받지 않게 하고, 작업 전 스냅샷 대비 변경 범위 검사,
테스트 스킵/우회 마커 스캔, 필수 체크가 전부 실제로 실행·통과했을
때만 COMPLETE를 내는 보고서 생성기(Markdown + JSON), GitHub Actions와
pre-commit 템플릿, 한/영 설치 가이드를 포함합니다.

Python 3.9+와 git이 있는 곳이면 어디서든 — 본인, 팀원, CI — 실행되고,
모델이 프롬프트를 따르는지나 특정 에이전트의 로컬 훅에 의존하지
않습니다.

솔직한 한계: 설정된 체크가 기록된 범위에서 기록된 종료 코드로
실행됐다는 것만 증명합니다. 버그나 보안 문제가 없다는 증명이 아니고,
테스트 품질 자체를 판단하지도 못합니다.

Oplo Works 제작. 라이트 저장소: MIT 라이선스.

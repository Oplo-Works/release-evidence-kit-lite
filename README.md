# Release Evidence Kit — Lite (free)

**Before merging AI-generated code, check what was actually verified.**

Your coding agent says "done, tests pass." Sometimes that's true.
Sometimes the tests never ran, or a skip marker quietly appeared in
the diff. The agent sounds equally confident either way. Exit codes
don't care how confident it sounded.

![Demo: agent claim vs real exit code 1, verdict NOT_COMPLETE](assets/terminal-proof.gif)

Actual output of `python3 fixtures/check_claim.py` in this repo
(synthetic demo repo; the claim, the broken code, and the skip marker
are invented fixtures):

```text
$ python3 fixtures/check_claim.py
Agent claim : All done. Tests pass, ready to merge.
Real command: python tests/test_app.py
Exit code   : 1
Last output : AssertionError
Changed     : src/app.py, tests/test_app.py

Verdict: NOT_COMPLETE - the claim was false. Exit codes don't care how confident the agent sounded.
```

## Use it on your own repo (1 minute)

Download the single-file checker into your repo and run your real
test command through it:

```bash
curl -O https://raw.githubusercontent.com/Oplo-Works/release-evidence-kit-lite/main/lite_check.py
python3 lite_check.py -- python3 -m pytest -q
```

Windows: use `python` instead of `python3`. Replace the command after
`--` with your own (`npm test`, `go test ./...`, ...).

`lite_check.py` runs that command, records the real exit code, and
scans your uncommitted changes (staged + unstaged + untracked, vs
HEAD) for test-skip / bypass markers (`.skip`, `pytest.mark.skip`,
`@ts-ignore`, `eslint-disable`, ...). Verdict is COMPLETE only if the
command passed **and** no new markers were added. Exit codes:
0 = COMPLETE, 1 = NOT_COMPLETE, 2 = usage/environment error.

Real run, clean change (sample repo):

```text
$ python3 lite_check.py -- python3 tests/test_app.py
Command     : python3 tests/test_app.py
Exit code   : 0  (0.0s)
  | ok
Changed     : 2 file(s) vs HEAD (staged+unstaged+untracked)
  - lite_check.py
  - src/app.py
Skip/bypass markers in added lines: none

Verdict: COMPLETE - command passed, no new skip/bypass markers in uncommitted changes.
```

Real run after the "agent" added a skip marker — tests still pass,
verdict still fails:

```text
$ python3 lite_check.py -- python3 tests/test_app.py
Command     : python3 tests/test_app.py
Exit code   : 0  (0.0s)
  | ok
Changed     : 3 file(s) vs HEAD (staged+unstaged+untracked)
  - lite_check.py
  - src/app.py
  - tests/test_app.py
Skip/bypass markers in added lines: 1
  ! tests/test_app.py: # pytest.mark.skip(reason='flaky')

Verdict: NOT_COMPLETE - 1 skip/bypass marker(s) added.
```

Requires Python 3.9+ and git. No dependencies, no network, no config.

Also in this repo:

- **[CHECKLIST.md](CHECKLIST.md)** — copy-paste release checklist that
  demands evidence (command, exit code, scope) instead of vibes.
- **[fixtures/check_claim.py](fixtures/check_claim.py)** — the demo
  above.
- **[docs/sample-evidence-report.md](docs/sample-evidence-report.md)**
  — what a full evidence report looks like.

## Free lite vs full kit ($39)

| | Lite (free, MIT) | Full kit ($39 one-time) |
|---|---|---|
| Run one test command, record exit code | ✅ | ✅ |
| Skip/bypass marker scan | uncommitted changes vs HEAD | committed diff vs base ref + working tree |
| Risk tiers (LIGHT / STANDARD / FULL) | — | ✅ migration never gets typo-level checks |
| Scope check vs pre-task snapshot | — | ✅ |
| Multiple required checks per tier | — | ✅ COMPLETE only if all ran + passed |
| Evidence report (Markdown + JSON) | — | ✅ for PRs / audit trail |
| GitHub Actions + pre-commit templates | — | ✅ |
| EN/KR setup guides | README | ✅ |

Full kit: [**Release Evidence Kit on Gumroad**](https://oploworks.gumroad.com/l/omzqvx?utm_source=github&utm_medium=readme&utm_campaign=lite)
($39, one-time). It runs anywhere Python 3.9+ and git run — you, a
teammate, or CI — and does not depend on a model obeying a prompt or
on any agent's local hooks.

Compatibility, honestly: this free lite kit is tested on Linux,
macOS, and Windows (GitHub Actions, Python 3.9 and 3.12,
2026-12-31). The paid kit shares the same cross-platform fixes;
its macOS/Windows CI run is pending a billing reset, so treat the
paid kit on those OSes as expected-to-work, not yet verified.

Honest limits: this proves the configured checks ran with the
recorded exit codes on the recorded scope. It does not prove absence
of bugs or security issues, and it can't judge whether your tests
are good.

By Oplo Works. Lite repo: MIT licensed.

---

## 한국어

**AI가 만든 코드를 머지하기 전에, 실제로 검증된 게 뭔지 확인하세요.**

코딩 에이전트가 "다 됐습니다, 테스트 통과했습니다"라고 말합니다.
사실일 때도 있지만, 테스트가 아예 실행되지 않았거나 diff에 스킵
마커가 조용히 추가됐을 때도 있습니다. 에이전트는 두 경우 모두
똑같이 자신 있게 말합니다. 종료 코드는 그 자신감에 관심이 없습니다.

위 GIF는 이 저장소의 `python3 fixtures/check_claim.py` 실제 출력입니다
(합성 데모 저장소이며, 주장·깨진 코드·스킵 마커는 픽스처입니다).

### 내 저장소에서 쓰기 (1분)

단일 파일 체커를 내 저장소에 내려받아 실제 테스트 명령을 통과시키세요.

```bash
curl -O https://raw.githubusercontent.com/Oplo-Works/release-evidence-kit-lite/main/lite_check.py
python3 lite_check.py -- python3 -m pytest -q
```

Windows에서는 `python3` 대신 `python`을 쓰세요. `--` 뒤 명령은
본인 것으로 바꾸면 됩니다 (`npm test`, `go test ./...` 등).

`lite_check.py`는 그 명령을 실행해 진짜 종료 코드를 기록하고,
커밋되지 않은 변경(스테이징+미스테이징+미추적, HEAD 대비)에서
테스트 스킵/우회 마커(`.skip`, `pytest.mark.skip`, `@ts-ignore`,
`eslint-disable` 등)를 스캔합니다. 명령이 통과하고 새 마커가 없을
때만 COMPLETE입니다. 종료 코드: 0 = COMPLETE, 1 = NOT_COMPLETE,
2 = 사용법/환경 오류. 실제 실행 예시는 위 영어 섹션의 COMPLETE /
NOT_COMPLETE 출력을 보세요.

Python 3.9+와 git만 필요합니다. 의존성 없음, 네트워크 없음, 설정 없음.

함께 들어 있는 것:

- **[CHECKLIST.md](CHECKLIST.md)** — 감이 아니라 증거(명령, 종료
  코드, 범위)를 요구하는 복사-붙여넣기용 릴리스 체크리스트.
- **[fixtures/check_claim.py](fixtures/check_claim.py)** — 위 데모.
- **[docs/sample-evidence-report.md](docs/sample-evidence-report.md)**
  — 전체 증거 보고서 예시.

### 무료 라이트 vs 전체 키트 ($39)

| | 라이트 (무료, MIT) | 전체 키트 ($39 일회성) |
|---|---|---|
| 테스트 명령 1개 실행 + 종료 코드 기록 | ✅ | ✅ |
| 스킵/우회 마커 스캔 | 커밋 전 변경 (HEAD 대비) | 커밋된 diff (base ref 대비) + 작업 트리 |
| 위험도 분류 (LIGHT / STANDARD / FULL) | — | ✅ 마이그레이션이 오타 수준 검증을 받지 않음 |
| 작업 전 스냅샷 대비 범위 검사 | — | ✅ |
| 등급별 필수 체크 여러 개 | — | ✅ 전부 실행·통과해야 COMPLETE |
| 증거 보고서 (Markdown + JSON) | — | ✅ PR/감사 기록용 |
| GitHub Actions + pre-commit 템플릿 | — | ✅ |
| 한/영 설치 가이드 | README | ✅ |

전체 키트: [**Gumroad Release Evidence Kit**](https://oploworks.gumroad.com/l/omzqvx?utm_source=github&utm_medium=readme&utm_campaign=lite)
($39, 일회성). Python 3.9+와 git이 있는 곳이면 어디서든 — 본인,
팀원, CI — 실행되고, 모델이 프롬프트를 따르는지나 특정 에이전트의
로컬 훅에 의존하지 않습니다.

호환성, 솔직히: 이 무료 라이트 키트는 Linux, macOS, Windows에서
테스트했습니다 (GitHub Actions, Python 3.9 및 3.12, 2026-12-31).
유료 키트도 같은 크로스플랫폼 수정을 공유하지만, macOS/Windows CI
실행은 결제 한도 리셋 대기 중이라 아직 "될 것으로 예상"이지
검증된 게 아닙니다.

솔직한 한계: 설정된 체크가 기록된 범위에서 기록된 종료 코드로
실행됐다는 것만 증명합니다. 버그나 보안 문제가 없다는 증명이 아니고,
테스트 품질 자체를 판단하지도 못합니다.

Oplo Works 제작. 라이트 저장소: MIT 라이선스.

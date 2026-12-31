# Release Evidence Report (sample)

- Generated: 2027-01-05T14:32:00+00:00
- Base ref: origin/main
- Risk tier: **FULL**
- Verdict: **NOT_COMPLETE**

## Changed files
- `db/migrations/001_drop_legacy.sql`
- `src/app.py`

## Tier reasons
- db/migrations/001_drop_legacy.sql: high-risk path -> FULL
- src/app.py: code/config -> at least STANDARD

## Checks actually run
- tests [required] **PASSED** exit=0 cmd=`python3 tests/test_app.py`
- migration-rehearsal [required] **NOT_RUN** exit=None cmd=`None`

## Scope
- Declared: ['src/**', 'tests/**', 'docs/**', 'db/**']
- Out of scope: (none)
- Pre-existing (unchanged since snapshot): (none / no snapshot)

## Bypass markers
- (none)

## Blockers
- required check migration-rehearsal: NOT_RUN

## What remains unverified
- FULL tier: human review of migration/auth/payment semantics is not
  automated by this kit
- behavior not covered by the configured checks

> This report proves only that the configured checks ran with the
> recorded exit codes on the recorded scope. It does not prove the
> absence of bugs or security issues.

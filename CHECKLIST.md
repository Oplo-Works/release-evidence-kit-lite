# Release checklist — before merging AI-generated code

Copy into your repo (e.g. `.github/pull_request_template.md`) and check
every box with evidence, not vibes.

- [ ] The exact verification command is named, and I ran it myself
      (or CI did) — not just the agent's summary of it.
- [ ] Exit code recorded: `0` or it isn't done.
- [ ] Changed files listed and compared against the requested scope.
      Nothing outside scope, no pre-existing work mixed in.
- [ ] Risk matched the verification: migration / auth / payment /
      deletion / secrets / CI changes got full checks, not typo-level.
- [ ] No new test-skip, type-ignore, or lint-disable markers in the diff.
- [ ] What remains unverified is written down (NOT_RUN items named,
      not silently dropped).
- [ ] Merge / deploy / production data / external send / payment
      approved by a human, separately from the agent's claim.

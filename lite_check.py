#!/usr/bin/env python3
"""Release Evidence Kit Lite - one-command claim checker.

Run this in your own git repo before merging AI-generated code:

    python3 lite_check.py -- python3 -m pytest -q
    python lite_check.py -- python -m pytest -q      (Windows)

It runs your real test command, records the actual exit code, and
scans your uncommitted changes (staged + unstaged + untracked, vs
HEAD) for test-skip / bypass markers an agent may have added
(.skip, pytest.mark.skip, @ts-ignore, eslint-disable, ...).

Verdict COMPLETE only if the command passed AND no new markers were
found. Anything else is NOT_COMPLETE.

Exit codes: 0 = COMPLETE, 1 = NOT_COMPLETE, 2 = usage/environment
error (not a git repo, command not found, timeout).

Stdlib only, Python 3.9+, git required. No network, no config file,
no report files. This lite version checks one command against your
working tree; the full kit adds risk tiers, scope-vs-snapshot
checking, committed-diff coverage, and Markdown+JSON evidence
reports: https://oploworks.gumroad.com/l/omzqvx
"""
import argparse
import os
import re
import subprocess
import sys
import time

VERSION = "lite-1.0.0"

SKIP_MARKERS = [
    r"\.skip\s*\(", r"\bxit\s*\(", r"\bxdescribe\s*\(",
    r"pytest\.mark\.skip", r"@unittest\.skip", r"@Disabled",
    r"test\.fixme\s*\(", r"describe\.skip", r"it\.skip",
    r"@ts-ignore", r"@ts-nocheck", r"eslint-disable",
    r"#\s*type:\s*ignore", r"#\s*noqa",
]
MARKER_RE = re.compile("|".join(SKIP_MARKERS))
MAX_SCAN_BYTES = 1_000_000


def git(repo, args):
    p = subprocess.run(["git"] + args, cwd=repo, capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    return p


def norm(path):
    return path.replace("\\", "/").strip().strip('"')


def changed_files(repo):
    """Staged + unstaged (vs HEAD) + untracked files."""
    files = set()
    for args in (["diff", "--name-only", "HEAD"],
                 ["ls-files", "--others", "--exclude-standard"]):
        p = git(repo, args)
        if p.returncode != 0:
            return None, p.stderr.strip()
        files.update(norm(l) for l in p.stdout.splitlines() if l.strip())
    return sorted(files), ""


def added_lines(repo):
    """(file, line) pairs added vs HEAD, from a zero-context diff."""
    p = git(repo, ["diff", "-U0", "HEAD"])
    if p.returncode != 0:
        return []
    out, current = [], None
    for line in p.stdout.splitlines():
        if line.startswith("+++ "):
            current = norm(line[4:])
            if current.startswith("b/"):
                current = current[2:]
        elif line.startswith("+") and not line.startswith("+++"):
            if current and current != "/dev/null":
                out.append((current, line[1:]))
    return out


def scan_markers(repo, files, self_rel):
    hits = []
    tracked_added = {}
    for f, line in added_lines(repo):
        tracked_added.setdefault(f, []).append(line)
    untracked = set()
    p = git(repo, ["ls-files", "--others", "--exclude-standard"])
    if p.returncode == 0:
        untracked = {norm(l) for l in p.stdout.splitlines() if l.strip()}
    for f in files:
        if f == self_rel:
            continue  # this file contains the marker patterns itself
        if f in untracked:
            path = os.path.join(repo, f)
            try:
                if not os.path.isfile(path) or \
                        os.path.getsize(path) > MAX_SCAN_BYTES:
                    continue
                with open(path, encoding="utf-8", errors="ignore") as fh:
                    lines = fh.read().splitlines()
            except OSError:
                continue
        else:
            lines = tracked_added.get(f, [])
        for i, line in enumerate(lines, 1):
            if MARKER_RE.search(line):
                hits.append((f, i if f in untracked else None,
                             line.strip()[:120]))
    return hits


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(
        description="Run a test command and scan uncommitted changes "
                    "for skip/bypass markers. Usage: lite_check.py "
                    "[--repo PATH] -- <command...>")
    ap.add_argument("--repo", default=".",
                    help="git repo to check (default: current directory)")
    ap.add_argument("--timeout", type=int, default=1800,
                    help="command timeout in seconds (default 1800)")
    ap.add_argument("--version", action="version", version=VERSION)
    ap.add_argument("command", nargs=argparse.REMAINDER,
                    help="test command after --, e.g. -- python3 -m pytest -q")
    args = ap.parse_args(argv)
    cmd = args.command[1:] if args.command[:1] == ["--"] else args.command
    if not cmd:
        ap.print_usage(sys.stderr)
        print("error: no test command given (use -- <command...>)",
              file=sys.stderr)
        return 2
    repo = os.path.abspath(args.repo)
    top = git(repo, ["rev-parse", "--show-toplevel"])
    if top.returncode != 0:
        print(f"error: {repo} is not inside a git repository",
              file=sys.stderr)
        return 2
    repo = top.stdout.strip()
    try:
        self_rel = norm(os.path.relpath(os.path.abspath(__file__), repo))
    except ValueError:
        self_rel = None  # different drive on Windows; nothing to exclude

    files, err = changed_files(repo)
    if files is None:
        print(f"error: git failed: {err}", file=sys.stderr)
        return 2
    hits = scan_markers(repo, files, self_rel)

    print(f"Command     : {' '.join(cmd)}")
    start = time.time()
    try:
        p = subprocess.run(cmd, cwd=repo, capture_output=True, text=True,
                           encoding="utf-8", errors="replace",
                           timeout=args.timeout)
    except subprocess.TimeoutExpired:
        print(f"Exit code   : TIMEOUT after {args.timeout}s")
        print("Verdict: NOT_COMPLETE - the check never finished.")
        return 1
    except OSError as e:
        print(f"error: could not run command: {e}", file=sys.stderr)
        return 2
    duration = time.time() - start
    print(f"Exit code   : {p.returncode}  ({duration:.1f}s)")
    tail = ((p.stdout or "") + (p.stderr or "")).strip().splitlines()
    for line in tail[-5:]:
        print(f"  | {line}")
    print(f"Changed     : {len(files)} file(s) vs HEAD "
          f"(staged+unstaged+untracked)")
    for f in files[:20]:
        print(f"  - {f}")
    if len(files) > 20:
        print(f"  ... and {len(files) - 20} more")
    if hits:
        print(f"Skip/bypass markers in added lines: {len(hits)}")
        for f, lineno, text in hits[:20]:
            where = f"{f}:{lineno}" if lineno else f
            print(f"  ! {where}: {text}")
    else:
        print("Skip/bypass markers in added lines: none")
    print()
    reasons = []
    if p.returncode != 0:
        reasons.append(f"command exited {p.returncode}")
    if hits:
        reasons.append(f"{len(hits)} skip/bypass marker(s) added")
    if reasons:
        print("Verdict: NOT_COMPLETE - " + "; ".join(reasons) + ".")
        return 1
    print("Verdict: COMPLETE - command passed, no new skip/bypass "
          "markers in uncommitted changes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

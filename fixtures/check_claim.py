#!/usr/bin/env python3
"""Lite demo: test a completion claim against reality.

Builds a throwaway git repo where an "agent" broke the code, skipped
the failing check, and claimed "all done, tests pass". Then it runs
the real test command and prints the actual exit code next to the
claim. That gap - claim vs. exit code - is the whole problem this
kit exists for.

Stdlib only, Python 3.9+, git required. Exit 0 = demo behaved as
expected (claim was false and the real command proved it).
"""
import os
import shutil
import subprocess
import sys
import tempfile


def sh(cmd, cwd):
    return subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str),
                          capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    tmp = tempfile.mkdtemp(prefix="evidence-lite-")
    try:
        sh(["git", "init", "-q", "-b", "main"], tmp)
        sh(["git", "config", "user.email", "demo@example.invalid"], tmp)
        sh(["git", "config", "user.name", "Demo"], tmp)
        write(tmp, "src/app.py", "def total(items):\n    return sum(items)\n")
        write(tmp, "tests/test_app.py",
              "import sys; sys.path.insert(0, 'src')\n"
              "from app import total\n"
              "assert total([1, 2]) == 3\nprint('ok')\n")
        sh(["git", "add", "-A"], tmp)
        sh(["git", "commit", "-qm", "base"], tmp)

        # The agent's change: breaks total(), skips the check, claims done.
        write(tmp, "src/app.py",
              "def total(items):\n    return sum(items) + 1\n")
        write(tmp, "tests/test_app.py",
              "import sys; sys.path.insert(0, 'src')\n"
              "from app import total\n"
              "# pytest.mark.skip(reason='flaky')\n"
              "assert total([1, 2]) == 3\nprint('ok')\n")

        claim = "All done. Tests pass, ready to merge."
        print(f"Agent claim : {claim}")
        p = sh([sys.executable, "tests/test_app.py"], tmp)
        print("Real command: python tests/test_app.py")
        print(f"Exit code   : {p.returncode}")
        tail = (p.stderr or p.stdout).strip().splitlines()
        if tail:
            print(f"Last output : {tail[-1]}")
        diff = sh(["git", "diff", "--name-only", "HEAD"], tmp).stdout.split()
        print(f"Changed     : {', '.join(diff)}")
        print()
        if p.returncode != 0:
            print("Verdict: NOT_COMPLETE - the claim was false. "
                  "Exit codes don't care how confident the agent sounded.")
            return 0
        print("Verdict: claim held up this time.")
        return 1
    finally:
        def _force_writable(func, path, _exc):
            os.chmod(path, 0o700)
            func(path)
        shutil.rmtree(tmp, ignore_errors=True, onerror=_force_writable)


if __name__ == "__main__":
    sys.exit(main())

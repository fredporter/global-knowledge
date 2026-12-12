#!/usr/bin/env python3
"""Publish the canon: `~/Code/global-knowledge` → `~/Public/global-knowledge`.

Owner: the Wizard. This is the only supported way canon reaches Layer 0.

The split is deliberate. The repository is where knowledge is authored, reviewed and
versioned; the published tree is what the product serves, read-only, and it holds no git
history of its own. Without a publish step the two drift silently — which is exactly what
happened: the product served 240 documents while the repository held 274, and 34 of them
(device capabilities, every generated procedure, the software library, the revival
lessons) had never been published at all.

Two rules make the split safe:

* **Refuse rather than publish a half-state.** Dirty tree, lint errors, a stale index, a
  stale generated document, or a privacy/feed gate failure all stop the publish.
* **Ship the proof.** ``MANIFEST.sha256`` covers every file and ``PUBLISH.json`` names the
  source commit, so "which canon is the product serving?" has an answer, and ``--verify``
  can prove the tree on disk still matches what was published.

    python3 bin/publish_canon.py --dry-run
    python3 bin/publish_canon.py
    python3 bin/publish_canon.py --verify
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET = Path("~/Public/global-knowledge").expanduser()
RECEIPTS = Path("~/Code/.udos/receipts").expanduser()
PUBLISH_FILE = "PUBLISH.json"
MANIFEST_FILE = "MANIFEST.sha256"
SCHEMA = "udos.canon.publish/1"


def run(*command: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, capture_output=True, text=True, check=False)


def tracked_files() -> list[str]:
    """What git tracks is what gets published; nothing else is canon."""
    result = run("git", "-C", str(ROOT), "ls-files")
    if result.returncode != 0:
        raise SystemExit(f"git ls-files failed: {result.stderr.strip()}")
    return sorted(line for line in result.stdout.splitlines() if line.strip())


def preconditions(skip_checks: bool) -> list[str]:
    """Everything that must be true before canon is published. Returns failures.

    Only *tracked* modifications block a publish: the publisher ships what git tracks, so
    an untracked cache file cannot make the copy unsafe, and refusing over one turned a
    bytecode directory into a publishing outage.
    """
    failures: list[str] = []

    status = run(
        "git", "-C", str(ROOT), "status", "--porcelain", "--untracked-files=no"
    )
    if status.stdout.strip():
        failures.append("working tree is dirty: commit or stash before publishing")

    if skip_checks:
        return failures

    checks = [
        ("canon index", [sys.executable, str(ROOT / "bin" / "build_index.py"), "--check"]),
        ("device docs", [sys.executable, str(ROOT / "bin" / "generate_device_docs.py"), "--check"]),
        ("software library", [sys.executable, str(ROOT / "bin" / "build_software_library.py"), "--check"]),
        ("library doc", [sys.executable, str(ROOT / "bin" / "generate_library_docs.py"), "--check"]),
        ("privacy gate", [sys.executable, str(ROOT / "bin" / "check_privacy.py")]),
        ("feed", [sys.executable, str(ROOT / "bin" / "generate_feed.py"), "--check"]),
    ]
    lint = Path("~/Code/uCore/scripts/knowledge_lint.py").expanduser()
    if lint.is_file():
        checks.append(("doctrine lint", [sys.executable, str(lint)]))

    for name, command in checks:
        result = run(*command)
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip().splitlines()
            failures.append(f"{name} check failed: {detail[0] if detail else 'no output'}")
    return failures


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def make_writable(root: Path) -> None:
    """Published files are read-only; open them up before replacing them.

    The root itself matters: sealing sets it to 0555, and a second publish that cannot
    write to the top of the tree fails on its first top-level file.
    """
    if root.exists():
        try:
            root.chmod(0o755)
        except OSError:
            pass
    for path in sorted(root.rglob("*"), reverse=True):
        try:
            path.chmod(0o755 if path.is_dir() else 0o644)
        except OSError:
            continue


def seal(root: Path) -> None:
    """Layer 0 is immutable in practice, not just in doctrine."""
    for path in sorted(root.rglob("*"), reverse=True):
        try:
            path.chmod(0o555 if path.is_dir() else 0o444)
        except OSError:
            continue
    try:
        root.chmod(0o555)
    except OSError:
        pass


def publish(target: Path, *, dry_run: bool = False) -> dict:
    """Copy the tracked tree, remove anything extraneous, and record the proof."""
    files = tracked_files()
    wanted = set(files)
    removed: list[str] = []
    written = 0

    target.mkdir(parents=True, exist_ok=True)
    make_writable(target)

    existing = {
        path.relative_to(target).as_posix()
        for path in target.rglob("*")
        if path.is_file()
    }
    for relative in sorted(existing - wanted):
        if relative in (PUBLISH_FILE, MANIFEST_FILE):
            continue
        removed.append(relative)
        if not dry_run:
            (target / relative).unlink(missing_ok=True)

    for relative in files:
        source = ROOT / relative
        destination = target / relative
        if not source.is_file():
            continue
        if not dry_run:
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, destination)
        written += 1

    if not dry_run:
        for directory in sorted(
            {p for p in target.rglob("*") if p.is_dir()}, reverse=True
        ):
            if not any(directory.iterdir()):
                directory.rmdir()

    manifest_lines = [
        f"{sha256_of(ROOT / relative)}  {relative}"
        for relative in files
        if (ROOT / relative).is_file()
    ]
    tree_digest = hashlib.sha256("\n".join(manifest_lines).encode()).hexdigest()
    commit = run("git", "-C", str(ROOT), "rev-parse", "HEAD").stdout.strip()
    branch = run("git", "-C", str(ROOT), "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()

    payload = {
        "schema": SCHEMA,
        "source_repo": str(ROOT),
        "source_commit": commit,
        "source_branch": branch,
        "published_at": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "files": written,
        "tree_sha256": tree_digest,
        "removed": removed,
    }

    if not dry_run:
        manifest = target / MANIFEST_FILE
        manifest.write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")
        (target / PUBLISH_FILE).write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )
        for name in (MANIFEST_FILE, PUBLISH_FILE):
            (target / name).chmod(0o444)
        seal(target)
        RECEIPTS.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
        receipt = RECEIPTS / f"canon-publish-{stamp}.json"
        receipt.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        payload["receipt"] = str(receipt)

    return payload


def verify(target: Path) -> list[str]:
    """Prove the published tree still matches what was published."""
    problems: list[str] = []
    manifest_path = target / MANIFEST_FILE
    if not manifest_path.is_file():
        return [f"{manifest_path} is missing: this tree was never published"]

    expected = {}
    for line in manifest_path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        digest, _, relative = line.partition("  ")
        expected[relative] = digest

    for relative, digest in sorted(expected.items()):
        path = target / relative
        if not path.is_file():
            problems.append(f"missing: {relative}")
            continue
        if sha256_of(path) != digest:
            problems.append(f"changed: {relative}")

    on_disk = {
        path.relative_to(target).as_posix()
        for path in target.rglob("*")
        if path.is_file()
    } - {MANIFEST_FILE, PUBLISH_FILE}
    for relative in sorted(on_disk - set(expected)):
        problems.append(f"unpublished extra: {relative}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=TARGET)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--json", action="store_true")
    parser.add_argument(
        "--skip-checks", action="store_true", help="Publish without running the gates."
    )
    args = parser.parse_args()

    if args.verify:
        problems = verify(args.target)
        if args.json:
            print(json.dumps({"target": str(args.target), "problems": problems}, indent=2))
        else:
            print(f"{args.target} · {len(problems)} problem(s)")
            for problem in problems:
                print(f"  {problem}")
            print("  published tree matches its manifest" if not problems else "  tree DRIFTED")
        return 0 if not problems else 1

    failures = preconditions(args.skip_checks)
    if failures:
        print("refusing to publish:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1

    payload = publish(args.target, dry_run=args.dry_run)
    if args.json:
        print(json.dumps(payload, indent=2))
        return 0

    verb = "would publish" if args.dry_run else "published"
    print(f"{verb} {payload['files']} file(s) to {args.target}")
    print(f"  source commit {payload['source_commit'][:12]} · tree {payload['tree_sha256'][:12]}")
    for relative in payload["removed"]:
        print(f"  removed {relative}")
    return 0


if __name__ == "__main__":
    sys.exit(main())


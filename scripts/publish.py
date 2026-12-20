"""Publish the prepared repository once, from the owner's authenticated computer.

No tokens or passwords are requested, stored, printed or passed as arguments.
Existing repositories or remotes are never overwritten.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

OWNER = "MaayooMoh"
REPO = f"{OWNER}/Python-Duplicate-Code-Detector"
DESCRIPTION = (
    "Machine Learning project for detecting duplicate and similar Python code "
    "using code similarity, feature engineering, and classification models."
)
ROOT = Path(__file__).resolve().parent.parent


def command(*args, capture=False, check=True):
    return subprocess.run(
        args, cwd=ROOT, text=True, capture_output=capture, check=check
    )


def output(*args):
    return command(*args, capture=True).stdout.strip()


def main():
    if not shutil.which("git") or not shutil.which("gh"):
        raise RuntimeError("Install Git and GitHub CLI before publishing.")

    # Verify the current account; prompt the owner to authenticate separately.
    result = command("gh", "api", "user", "--jq", ".login", capture=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(
            "GitHub authentication/API unavailable. Run gh auth login --hostname "
            "github.com --git-protocol https --web, then gh auth status."
        )
    if result.stdout.strip().lower() != OWNER.lower():
        raise RuntimeError(f"Sign into the intended GitHub account: {OWNER}.")

    if output("git", "status", "--porcelain"):
        raise RuntimeError("The local repository has uncommitted changes; review them first.")
    if output("git", "branch", "--show-current") != "main":
        raise RuntimeError("Switch to the stable main branch first.")
    if output("git", "remote"):
        raise RuntimeError("A remote already exists. Stop and review it; never overwrite it.")
    for ref in ("refs/heads/main", "refs/heads/develop", "refs/tags/milestone-1"):
        output("git", "rev-parse", "--verify", ref)

    existing = command(
        "gh", "repo", "view", REPO, "--json", "nameWithOwner",
        capture=True, check=False
    )
    if existing.returncode == 0:
        raise RuntimeError(f"{REPO} already exists. Ask the owner before proceeding.")

    # Only create a new repository. GitHub rejects this command if the name is taken;
    # the command never updates an existing repository.
    print(f"Creating new public repository {REPO}...", flush=True)
    command("gh", "auth", "setup-git")
    command(
        "gh", "repo", "create", REPO, "--public",
        "--description", DESCRIPTION, "--source", ".", "--remote", "origin", "--push"
    )
    command("git", "push", "-u", "origin", "develop")
    command("git", "push", "origin", "refs/tags/milestone-1")

    metadata = json.loads(output(
        "gh", "repo", "view", REPO, "--json",
        "nameWithOwner,visibility,defaultBranchRef,url"
    ))
    if metadata["nameWithOwner"].lower() != REPO.lower():
        raise RuntimeError("Unexpected remote owner or repository name.")
    if metadata["visibility"] != "PUBLIC":
        raise RuntimeError("The repository is not public.")
    if metadata["defaultBranchRef"]["name"] != "main":
        raise RuntimeError("Default branch is not main; review repository settings.")
    print("Verified remote URL:", metadata["url"])
    remote_refs = {}
    for line in output("git", "ls-remote", "--refs", "origin").splitlines():
        sha, ref = line.split("\t")
        remote_refs[ref] = sha
    for ref in ("refs/heads/main", "refs/heads/develop", "refs/tags/milestone-1"):
        if remote_refs.get(ref) != output("git", "rev-parse", ref):
            raise RuntimeError(f"Remote reference not verified: {ref}")
        print("Verified", ref, remote_refs[ref])
    print("Published and verified successfully.")


if __name__ == "__main__":
    if "--help" in sys.argv:
        print("Run this script once from a GitHub CLI-authenticated computer to create")
        print(f"the new public repository {REPO}. Existing repositories are untouched.")
        sys.exit(0)
    try:
        main()
    except (RuntimeError, subprocess.CalledProcessError, OSError, ValueError) as exc:
        print(f"STOP: {exc}", file=sys.stderr)
        print(
            "If creation partially succeeded, inspect GitHub and origin before retrying; "
            "this helper never overwrites or force-pushes an existing repository.",
            file=sys.stderr,
        )
        sys.exit(1)

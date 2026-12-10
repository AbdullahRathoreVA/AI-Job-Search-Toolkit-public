# -*- coding: utf-8 -*-
"""Publish a committed revision of this private repository to the public showcase repository.

Only the files listed below leave this repository: the launch kit (landing page, marketing
copy, listing images) and the build scripts that hold no paid content. The paid product
files and their generators, client deliveries and one-off tools stay private. Files are read
from git, so uncommitted and untracked files are never published.

    python scripts/sync_public.py --dry-run                 # list what would be published
    python scripts/sync_public.py                           # publish HEAD to the public main
    python scripts/sync_public.py --branch NAME -m "..."    # publish to a branch, for a pull request
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PUBLIC_REPOSITORY = "https://github.com/AbdullahRathoreVA/AI-Job-Search-Toolkit-public.git"
TEMP = Path(os.environ.get("SYNC_TEMP") or ("D:/.tmp" if Path("D:/").exists() else tempfile.gettempdir()))
MIRROR = TEMP / "ai-job-search-toolkit-public"

PUBLIC = {
    # launch kit
    "CONTENT_ENGINE.md", "EMAIL_SEQUENCE.md", "FIVERR_GIG_KIT.md", "LAUNCH_CHECKLIST.md", "LAUNCH_PLAYBOOK.md",
    "LISTING_KIT.md", "LOCAL_SALES_KIT.md", "MARKETING/30_DAY_CALENDAR.md", "MARKETING/CONTENT_PACK.md",
    "MARKETING/EMAIL_SEQUENCE.md", "COVER_horizontal.png", "COVER_main_square.png", "FIVERR_gig_image.png",
    "KDP_kindle_cover.png", "LISTING_value_stack.png", "LISTING_whats_inside.png", "PREVIEW_lead_magnet.png",
    "PREVIEW_linkedin_checklist.png", "PREVIEW_prompts_inside.png", "PREVIEW_whats_inside.png",
    "PREVIEW_whats_inside_page.png",
    # code that draws the launch kit
    "_build/_paths.py", "_build/build_cover.py", "_build/build_extra_images.py", "_build/build_fiverr_image.py",
    "_build/build_fiverr_portfolio.py", "_build/build_fiverr_sample.py", "_build/build_leadmagnet.py",
    "_build/build_previews.py", "scripts/sync_public.py", "tests/test_build.py",
}
PUBLIC_DIRS = ("sales-website/",)
RENAMED = {"scripts/public/README.md": "README.md", "scripts/public/gitignore": ".gitignore",
           "scripts/public/requirements.txt": "requirements.txt"}
# Refused even if someone adds them above: the paid files, their generators, client work, private tools.
NEVER = re.compile(r"(^|/)(\.env|DELIVERY_|0[0-5]_|GO_LIVE|KDP_eBook|LEAD_MAGNET_|CAREERMIND_|CareerMind_Reel)"
                   r"|(^|/)(build_(prompts|guides|resume_coverletter|tracker|kdp_ebook)|capture_\w+|extract_frames)\.py$"
                   r"|\.(pdf|docx|xlsx|zip|mp4|pem|key|p12|pfx)$", re.I)
KEYLIKE = re.compile(r"sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_\w{20,}|AKIA[0-9A-Z]{16}"
                     r"|AIza[0-9A-Za-z_-]{35}|xox[abprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY"
                     r"|(password|passwd|secret|api_?key|token)\s*[:=]\s*['\"][^'\"\s]{6,}", re.I)


def git(*args, cwd=REPO, text=True):
    run = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=text)
    if run.returncode:
        sys.exit(f"git {' '.join(args)} failed: {run.stderr if text else run.stderr.decode(errors='replace')}")
    return run.stdout.strip() if text else run.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--branch", default="main", help="public branch to push to (default main)")
    parser.add_argument("--revision", default="HEAD", help="private revision to publish (default HEAD)")
    parser.add_argument("-m", "--message", default="Update the showcase from the private repository")
    parser.add_argument("--dry-run", action="store_true", help="list the files and stop")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9/_.-]*", args.branch):
        sys.exit("Invalid branch name")
    git("check-ref-format", "--branch", args.branch)
    revision = git("rev-parse", "--verify", args.revision + "^{commit}")

    tracked = set(git("ls-tree", "-r", "--name-only", revision).splitlines())
    missing = sorted((PUBLIC | set(RENAMED)) - tracked)
    if missing:
        sys.exit("Listed for the public repository but not in " + revision[:7] + ": " + ", ".join(missing))
    files = {path: path for path in tracked if path in PUBLIC or path.startswith(PUBLIC_DIRS)}
    files.update(RENAMED)
    blocked = sorted(path for path in files if NEVER.search(path))
    if blocked:
        sys.exit("Refusing to publish private files: " + ", ".join(blocked))
    contents = {public: git("cat-file", "blob", f"{revision}:{private}", text=False) for private, public in files.items()}
    flagged = []
    for public, data in contents.items():
        try:
            if KEYLIKE.search(data.decode("utf-8")):
                flagged.append(public)
        except UnicodeDecodeError:
            pass  # images
    if flagged:
        sys.exit("Refusing to publish files that look like they hold a key or password: " + ", ".join(flagged))
    print(f"{len(contents)} files to publish from {revision[:7]}; {len(tracked) - len(files)} private files stay here")
    if args.dry_run:
        print("\n".join(sorted(contents)))
        return

    TEMP.mkdir(parents=True, exist_ok=True)
    if not (MIRROR / ".git").exists():
        git("clone", "-q", PUBLIC_REPOSITORY, str(MIRROR), cwd=TEMP)
    if git("remote", "get-url", "origin", cwd=MIRROR).removesuffix(".git") != PUBLIC_REPOSITORY.removesuffix(".git"):
        sys.exit("Unexpected remote in " + str(MIRROR))
    git("fetch", "-q", "--prune", "origin", cwd=MIRROR)
    has_branch = git("ls-remote", "--heads", "origin", args.branch, cwd=MIRROR)
    git("checkout", "-q", "-f", "--detach", "origin/" + (args.branch if has_branch else "main"), cwd=MIRROR)
    for item in MIRROR.iterdir():  # start from an empty tree, so files dropped from the list leave the public repo
        if item.name == ".git":
            continue
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()
    for public, data in contents.items():
        (MIRROR / public).parent.mkdir(parents=True, exist_ok=True)
        (MIRROR / public).write_bytes(data)
    git("add", "-A", cwd=MIRROR)
    if not git("status", "--porcelain", cwd=MIRROR):
        print("The public repository already matches " + revision[:7] + "; nothing to push")
        return
    who = ["-c", "user.name=" + git("config", "user.name"), "-c", "user.email=" + git("config", "user.email")]
    git(*who, "commit", "-q", "-m", args.message, cwd=MIRROR)
    git("push", "-q", "origin", "HEAD:refs/heads/" + args.branch, cwd=MIRROR)
    print(f"Pushed {git('rev-parse', '--short', 'HEAD', cwd=MIRROR)} to {args.branch} of {PUBLIC_REPOSITORY}")


if __name__ == "__main__":
    main()

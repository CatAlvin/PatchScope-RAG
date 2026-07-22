from pathlib import Path
import json

import httpx


OWNER = "pytest-dev"
REPO = "pytest"
ISSUE_NUMBER = 3260
PR_NUMBER = 3267


ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = ROOT / "workspace" / "cache" / "github"

ISSUE_CACHE = (
    CACHE_DIR
    / f"{OWNER}__{REPO}__issue_{ISSUE_NUMBER}.json"
)

PR_CACHE = (
    CACHE_DIR
    / f"{OWNER}__{REPO}__pr_{PR_NUMBER}.json"
)

PR_FILES_CACHE = (
    CACHE_DIR
    / f"{OWNER}__{REPO}__pr_{PR_NUMBER}_files.json"
)

TASK_FILE = ROOT / "data" / "tasks.jsonl"


HEADERS = {
    "Accept": "application/vnd.github+json",
    "X-GitHub-Api-Version": "2026-03-10",
    "User-Agent": "PatchScope-RAG",
}


def load_or_fetch(url: str, cache_file: Path):
    if cache_file.exists():
        data = json.loads(cache_file.read_text(encoding="utf-8"))
        return data, "local cache"

    response = httpx.get(
        url,
        headers=HEADERS,
        timeout=20.0,
        follow_redirects=True,
    )
    response.raise_for_status()

    data = response.json()

    cache_file.parent.mkdir(parents=True, exist_ok=True)
    cache_file.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    return data, f"GitHub API ({response.status_code})"


def is_test_file(file_path: str) -> bool:
    path = Path(file_path)

    return (
        file_path.startswith("tests/")
        or file_path.startswith("testing/")
        or file_path.startswith("test/")
        or path.name.startswith("test_")
    )


if not ISSUE_CACHE.exists():
    raise FileNotFoundError(
        "Issue cache not found. "
        "Run: python -m scripts.step01_fetch_issue"
    )


issue = json.loads(ISSUE_CACHE.read_text(encoding="utf-8"))


pr_url = (
    f"https://api.github.com/repos/"
    f"{OWNER}/{REPO}/pulls/{PR_NUMBER}"
)

pr_files_url = (
    f"https://api.github.com/repos/"
    f"{OWNER}/{REPO}/pulls/{PR_NUMBER}/files"
    f"?per_page=100"
)


pr, pr_source = load_or_fetch(pr_url, PR_CACHE)

changed_file_records, files_source = load_or_fetch(
    pr_files_url,
    PR_FILES_CACHE,
)

required_pr_fields = [
    "merged",
    "base",
    "head",
    "html_url",
]

missing_fields = [
    field
    for field in required_pr_fields
    if field not in pr
]

if missing_fields:
    raise RuntimeError(
        "PR metadata is incomplete. "
        f"Missing fields: {missing_fields}. "
        f"Received URL: {pr.get('url', 'unknown')}"
    )

if not pr["merged"]:
    raise RuntimeError(
        f"Pull request #{PR_NUMBER} is not merged."
    )


changed_files_all = [
    record["filename"]
    for record in changed_file_records
]

gold_files = [
    file_path
    for file_path in changed_files_all
    if file_path.endswith(".py")
]

gold_test_files = [
    file_path
    for file_path in gold_files
    if is_test_file(file_path)
]

gold_source_files = [
    file_path
    for file_path in gold_files
    if not is_test_file(file_path)
]


title = issue["title"].strip()
body = (issue.get("body") or "").strip()
query = f"{title}\n\n{body}".strip()


task = {
    "task_id": f"{OWNER}__{REPO}__issue_{ISSUE_NUMBER}",
    "repository": f"{OWNER}/{REPO}",
    "repo_url": f"https://github.com/{OWNER}/{REPO}.git",
    "issue_number": ISSUE_NUMBER,
    "issue_url": issue["html_url"],
    "pr_number": PR_NUMBER,
    "pr_url": pr["html_url"],
    "base_branch": pr["base"]["ref"],
    "base_commit": pr["base"]["sha"],
    "head_commit": pr["head"]["sha"],
    "merge_commit": pr.get("merge_commit_sha"),
    "query": query,
    "changed_files_all": changed_files_all,
    "gold_files": gold_files,
    "gold_source_files": gold_source_files,
    "gold_test_files": gold_test_files,
}


TASK_FILE.parent.mkdir(parents=True, exist_ok=True)
TASK_FILE.write_text(
    json.dumps(task, ensure_ascii=False) + "\n",
    encoding="utf-8",
)


print(f"Issue: #{ISSUE_NUMBER}")
print(f"Pull request: #{PR_NUMBER}")
print(f"PR metadata source: {pr_source}")
print(f"PR files source: {files_source}")
print(f"Merged: {pr['merged']}")
print(f"Base branch: {pr['base']['ref']}")
print(f"Base commit candidate: {pr['base']['sha']}")
print(f"Head commit: {pr['head']['sha']}")
print(f"Changed files reported by PR: {len(changed_files_all)}")

print("\nAll changed files:")

for file_path in changed_files_all:
    print(f"  - {file_path}")

print("\nGold Python files:")

for file_path in gold_files:
    print(f"  - {file_path}")

print("\nImplementation files:")

for file_path in gold_source_files:
    print(f"  - {file_path}")

print("\nTest files:")

for file_path in gold_test_files:
    print(f"  - {file_path}")

print(f"\nTask written to: {TASK_FILE}")
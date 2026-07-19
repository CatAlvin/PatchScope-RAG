from pathlib import Path
import json

import httpx


OWNER = "pytest-dev"
REPO = "pytest"
ISSUE_NUMBER = 3260


ROOT = Path(__file__).resolve().parents[1]

CACHE_FILE = (
    ROOT
    / "workspace"
    / "cache"
    / "github"
    / f"{OWNER}__{REPO}__issue_{ISSUE_NUMBER}.json"
)


if CACHE_FILE.exists():
    issue = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    source = "local cache"
    status = "no request"
    remaining = "no request"

else:
    url = (
        f"https://api.github.com/repos/"
        f"{OWNER}/{REPO}/issues/{ISSUE_NUMBER}"
    )

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2026-03-10",
        "User-Agent": "PatchScope-RAG",
    }

    response = httpx.get(
        url,
        headers=headers,
        timeout=20.0,
        follow_redirects=True,
    )

    status = response.status_code
    response.raise_for_status()

    issue = response.json()

    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    CACHE_FILE.write_text(
        json.dumps(issue, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    source = "GitHub API"
    remaining = response.headers.get(
        "x-ratelimit-remaining",
        "unknown",
    )


kind = "Pull Request" if "pull_request" in issue else "Issue"

labels = (
    ", ".join(label["name"] for label in issue.get("labels", []))
    or "(none)"
)

body = (issue.get("body") or "").strip()
preview = body[:700] + ("..." if len(body) > 700 else "")


print(f"Source: {source}")
print(f"HTTP status: {status}")
print(f"Rate limit remaining: {remaining}")
print(f"Type: {kind}")
print(f"Repository: {OWNER}/{REPO}")
print(f"Number: #{issue['number']}")
print(f"Title: {issue['title']}")
print(f"State: {issue['state']}")
print(f"Labels: {labels}")
print(f"URL: {issue['html_url']}")
print(f"Cache file: {CACHE_FILE}")

print("\nBody preview:\n")
print(preview or "(empty)")
from fastapi import FastAPI, Request
from analysis.static_analyzer import run_pylint, run_flake8
from ai.llm_client import query_llm
from github_integration.github_client import comment_on_pr, push_changes_and_create_branch
from utils.git_utils import clone_or_update_repo

app = FastAPI()

@app.post("/webhook")
async def on_pr(event: Request):
    payload = await event.json()
    if payload.get("action") not in ("opened", "synchronize"):
        return {"msg": "ignored"}
    repo_full = payload["repository"]["full_name"]
    pr_number = payload["number"]
    pr = gh.get_repo(repo_full).get_pull(pr_number)
    clone_path = clone_or_update_repo(repo_full)
    # Static Analysis
    pylint_issues = run_pylint(clone_path)
    flake8_issues = run_flake8(clone_path)
    # LLM Suggestions
    prompt = STATIC_PROMPT.format(issues_json=pylint_issues)
    suggestion = query_llm(prompt)
    comment_on_pr(pr, suggestion)
    # Optionally apply autopep8
    # ... (similar for refactoring)
    return {"msg": "processed"}

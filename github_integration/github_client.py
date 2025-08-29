from github import Github
from config import GITHUB_TOKEN

gh = Github(GITHUB_TOKEN)

def fetch_open_prs(repo_name: str):
    repo = gh.get_repo(repo_name)
    return list(repo.get_pulls(state="open"))

def comment_on_pr(pr, message: str):
    pr.create_issue_comment(message)

def push_changes_and_create_branch(local_repo_path: str, branch_name: str, commit_message: str):
    from git import Repo
    repo = Repo(local_repo_path)
    new_branch = repo.create_head(branch_name)
    new_branch.checkout()
    repo.git.add(all=True)
    repo.index.commit(commit_message)
    origin = repo.remote(name="origin")
    origin.push(branch_name)
    return branch_name

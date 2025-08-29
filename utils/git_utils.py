import os
from git import Repo

def clone_or_update_repo(repo_full_name: str, base_dir: str = "repos") -> str:
    path = os.path.join(base_dir, repo_full_name.replace("/", "_"))
    if os.path.isdir(path):
        repo = Repo(path)
        repo.remotes.origin.pull()
    else:
        Repo.clone_from(f"https://github.com/Agentic_Debugger.git", path)
    return path

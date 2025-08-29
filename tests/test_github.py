import pytest
from github_integration.github_client import fetch_open_prs

def test_fetch_open_prs(monkeypatch):
    class DummyPR:
        pass
    class DummyRepo:
        def get_pulls(self, state):
            return [DummyPR()]
    monkeypatch.setattr("github.Github.get_repo", lambda self, name: DummyRepo())
    prs = fetch_open_prs("dummy/repo")
    assert len(prs) == 1

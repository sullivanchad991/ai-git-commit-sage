# -*- coding: utf-8 -*-
from src.diff_parser import DiffParser
from src.generator import CommitSage

def test_diff_classifier():
    patch = "+ def test_something(): assert True"
    parsed = DiffParser.parse_patch(patch)
    assert parsed["type"] == "test"

def test_commit_generation():
    patch = "+ def fix_auth(): return True"
    msg = CommitSage.generate_commit_message(patch, scope="auth")
    assert "fix(auth):" in msg

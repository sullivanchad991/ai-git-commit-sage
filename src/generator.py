# -*- coding: utf-8 -*-
from src.diff_parser import DiffParser

class CommitSage:
    @staticmethod
    def generate_commit_message(diff_str: str, scope: str = "core") -> str:
        parsed = DiffParser.parse_patch(diff_str)
        t = parsed["type"]
        summary = f"{t}({scope}): implement changes across {parsed['added_count']} lines"
        body = f"Added {parsed['added_count']} lines, removed {parsed['removed_count']} lines."
        return f"{summary}\n\n{body}"

if __name__ == "__main__":
    sample_diff = '''
+def calculate_metrics(data):
+    # fix bug in calculation
+    return sum(data) / len(data)
-def old_calc(data): pass
'''
    msg = CommitSage.generate_commit_message(sample_diff, scope="metrics")
    print("=== Generated Commit Message ===")
    print(msg)

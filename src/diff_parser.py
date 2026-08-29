# -*- coding: utf-8 -*-
import re
from typing import Dict, List

class DiffParser:
    @staticmethod
    def parse_patch(patch_str: str) -> Dict[str, Any]:
        lines = patch_str.splitlines()
        added_lines = [l[1:] for l in lines if l.startswith("+") and not l.startswith("+++")]
        removed_lines = [l[1:] for l in lines if l.startswith("-") and not l.startswith("---")]

        # Categorize change type
        is_test = any("test" in l.lower() or "assert" in l.lower() for l in added_lines)
        is_fix = any("fix" in l.lower() or "bug" in l.lower() or "error" in l.lower() for l in added_lines)
        is_docs = any(".md" in l or "readme" in l.lower() for l in lines)

        change_type = "feat"
        if is_test:
            change_type = "test"
        elif is_docs:
            change_type = "docs"
        elif is_fix:
            change_type = "fix"

        return {
            "type": change_type,
            "added_count": len(added_lines),
            "removed_count": len(removed_lines),
            "added_samples": added_lines[:3]
        }

# AI Git Commit Sage

> **Course Assignment / 课程作业**: Automated Software Engineering & DevTools
> **Author / 提交人**: Student Project
> **Description**: Analyzes staged Git code changes, recognizes affected architectural layers, and generates standardized Conventional Commits messages.

## Features
- **Diff Classifier**: Detects `feat`, `fix`, `refactor`, `test`, and `docs` based on changed tokens.
- **Breaking Change Detection**: Identifies removed API methods and breaking schema modifications.
- **Sensitive File Guard**: Alerts if secrets or `.env` files are accidentally staged.

## Usage
```bash
python -m src.generator
```

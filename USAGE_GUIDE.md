### 5. `USAGE_GUIDE.md`
Meets the user documentation deliverable.

```markdown
# User Usage Guide

## 1. Running a Comparison
- **With API Keys:** Ensure `.env` contains valid `OPENAI_API_KEY` and `GEMINI_API_KEY` values, then run `python showdown.py`.
- **Without API Keys (Demo Mode):** Run `python showdown.py --mock` to simulate the benchmark and inspect the output format.

## 2. Customizing Prompts
Open `prompts.json` and add or edit objects using this structure:
```json
{
  "id": "P6",
  "category": "Your Category",
  "strategy": "Prompt engineering technique used",
  "prompt": "Your prompt text here"
}
# Testing & Validation Report

## Part 1: FreshBox Experiment Verification (Google Gemini vs. Claude)
Audit of Experiment 1 (FreshBox weekly meal-kit price-increase email: `$59.99/week` to `$64.99/week`, effective January 6, 2027).

| Test ID | Verification Check | Google Gemini Result | Claude Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **EXP-01** | Core facts included (FreshBox, old/new prices, Jan 6, 2027 date) | Verified in visible output | Verified in visible output | **PASS** |
| **EXP-02** | Business rationale included (Ingredients +12%, Delivery +8%) | Verified in visible output | Verified in visible output | **PASS** |
| **EXP-03** | Customer options & timing (4 deliveries at old price, pause/cancel) | Options described; skip-week detail added | Old-price timing clarified; full options cut off | **PARTIAL** |
| **EXP-04** | Prompt parity & constraint check (<200 words, subject line, tone) | Prompt collapsed in screenshot; requires full text audit | Subject line & tone verified; word count cut off | **PENDING** |

### Experiment 1 Findings
* **Instruction Adherence:** Both models accurately communicated the price change and business reasons, though Gemini added an unverified skip-week option that must be checked against the full prompt.
* **Action Required for Final Scoring:** Expand Gemini's prompt screenshot and capture Claude's full email closing to complete the 20-point rubric in `README.md`.

---

## Part 2: Automated Benchmark Script Verification (`showdown.py`)
Validation of the accompanying Python CLI tool used to run repeatable multi-prompt tests across models.

| Test ID | Scenario | Command | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| **CLI-01** | Offline fallback execution | `python showdown.py --mock` | Generates `results/evaluation_report.md` across all 5 prompts without API keys | **PASS** |
| **CLI-02** | Prompt dataset validation | `python -m json.tool prompts.json` | Valid JSON array containing 5 multi-complexity prompts | **PASS** |
| **CLI-03** | Few-shot classification adherence (`P4`) | Run `P4` in `showdown.py` | Returns `NEUTRAL` classification without conversational filler | **PASS** |
| **CLI-04** | Strict JSON output constraint (`P5`) | `json.loads()` on model output | Raw response parses as valid JSON without markdown code fences | **PASS** |
```[cite: 1]

<FollowUp label="Add the FreshBox prompt to prompts.json too?" query="Update prompts.json and showdown.py so the FreshBox price-increase email task from Experiment 1 is included as one of the test prompts."/>
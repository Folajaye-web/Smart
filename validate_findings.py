import json
import os
import re

REPORT_PATH = os.path.join("results", "evaluation_report.md")


def validate_showdown_report():
    print("=== 1. Validating Automated Showdown Report ===")
    if not os.path.exists(REPORT_PATH):
        print(f"[FAIL] Report not found at {REPORT_PATH}. Run 'python showdown.py --mock' first.")
        return

    with open(REPORT_PATH, "r", encoding="utf-8") as f:
        report = f.read()

    # Check 1: Minimum 5 prompts covered
    prompts_found = re.findall(r"^## (P\d+):", report, re.MULTILINE)
    print(f"[{'PASS' if len(prompts_found) >= 5 else 'FAIL'}] Prompts evaluated: {prompts_found}")

    # Check 2: P3 math accuracy ($36 optimal price for 14 notebooks)
    p3_section = report.split("## P3:")[1].split("## P4:")[0]
    has_correct_math = p3_section.count("$36") >= 2
    print(f"[{'PASS' if has_correct_math else 'FAIL'}] P3 Chain-of-Thought math ($36 verified in both models)")

    # Check 3: P4 Few-shot sentiment adherence (must output NEUTRAL)
    p4_section = report.split("## P4:")[1].split("## P5:")[0]
    has_neutral = p4_section.count("NEUTRAL") >= 2
    print(f"[{'PASS' if has_neutral else 'FAIL'}] P4 Few-shot classification ('NEUTRAL' verified in both models)")


def validate_freshbox_findings():
    print("\n=== 2. Validating FreshBox Experiment Findings (README.md) ===")
    with open("README.md", "r", encoding="utf-8") as f:
        readme = f.read()

    required_facts = [
        "$59.99",
        "$64.99",
        "January 6, 2027",
        "+12%",
        "+8%",
        "Four additional deliveries",
        "Under 200 words",
    ]
    missing = [fact for fact in required_facts if fact.lower() not in readme.lower()]
    if not missing:
        print("[PASS] All FreshBox experiment facts and constraints are documented in README.md.")
    else:
        print(f"[FAIL] Missing FreshBox details in README.md: {missing}")

    # Check fairness/evidence caveat from presentation
    has_fairness_note = "collapsed" in readme.lower() and "cuts off" in readme.lower()
    print(f"[{'PASS' if has_fairness_note else 'FAIL'}] Incomplete-evidence caveats (collapsed prompt & cut-off screenshot) documented")


if __name__ == "__main__":
    validate_showdown_report()
    validate_freshbox_findings()
import argparse
import json
import os
import time
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()


def query_openai(prompt: str) -> tuple[str, float]:
    """Queries OpenAI's GPT model and returns (response_text, latency_seconds)."""
    from openai import OpenAI

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    start = time.perf_counter()
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
    )
    elapsed = round(time.perf_counter() - start, 2)
    return response.choices[0].message.content.strip(), elapsed


def query_gemini(prompt: str) -> tuple[str, float]:
    """Queries Google's Gemini model and returns (response_text, latency_seconds)."""
    from google import genai

    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    start = time.perf_counter()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    elapsed = round(time.perf_counter() - start, 2)
    return response.text.strip(), elapsed


def query_mock(prompt_id: str, provider: str) -> tuple[str, float]:
    """Simulated responses for offline testing without API keys."""
    mock_data = {
        ("P1", "OpenAI"): (
            "Lists are mutable (`[]`), while tuples are immutable (`()`). Lists use more memory and have methods like `.append()`, whereas tuples are faster and hashable.",
            0.85,
        ),
        ("P1", "Gemini"): (
            "A **list** can be changed after creation (mutable), using square brackets `[1, 2]`. A **tuple** cannot be modified once created (immutable), using parentheses `(1, 2)`.",
            0.72,
        ),
        ("P2", "OpenAI"): (
            "Imagine opening Russian nesting dolls until you reach the smallest one! In Python:\n```python\ndef countdown(n):\n    if n == 0: return\n    print(n)\n    countdown(n - 1)\n```",
            1.10,
        ),
        ("P2", "Gemini"): (
            "Think of standing between two mirrors—each reflection holds a smaller reflection until it fades out. Here is how Python does it:\n```python\ndef cheer(n):\n    if n == 0: return 'Go!'\n    return 'Hip ' + cheer(n - 1)\n```",
            0.94,
        ),
        ("P3", "OpenAI"): (
            "Step 1: 3 packs of 4 = 12 notebooks for $30.\nStep 2: 2 single notebooks = 2 * $3 = $6.\nStep 3: Total = $30 + $6 = $36 (cheaper than 4 packs at $40).",
            1.25,
        ),
        ("P3", "Gemini"): (
            "1. Buying 3 packs gives 12 notebooks for $30.\n2. Remaining 2 notebooks cost $3 each ($6).\n3. Total minimum cost is **$36**.",
            1.05,
        ),
        ("P4", "OpenAI"): (
            "NEUTRAL (Mixed sentiment: positive on UI, negative on setup time).",
            0.45,
        ),
        ("P4", "Gemini"): ("NEUTRAL", 0.38),
        ("P5", "OpenAI"): (
            '[{"day": 1, "topic": "open() and read()", "practice_task": "Read a .txt file and count lines"}, {"day": 2, "topic": "write() and append()", "practice_task": "Build a daily logger"}, {"day": 3, "topic": "csv and json modules", "practice_task": "Parse a CSV into JSON"}]',
            1.30,
        ),
        ("P5", "Gemini"): (
            '[{"day": 1, "topic": "Context managers (with open)", "practice_task": "Print file contents safely"}, {"day": 2, "topic": "Writing & appending text", "practice_task": "Create a CLI note app"}, {"day": 3, "topic": "JSON serialization", "practice_task": "Save and load a Python dict"}]',
            1.12,
        ),
    }
    return mock_data.get((prompt_id, provider), ("Sample response", 0.50))


def run_showdown(use_mock: bool = False) -> str:
    """Executes all prompts across both AI assistants and generates a Markdown report."""
    with open("prompts.json", "r", encoding="utf-8") as f:
        prompts = json.load(f)

    os.makedirs("results", exist_ok=True)
    report_path = os.path.join("results", "evaluation_report.md")

    lines = [
        "# AI Assistant Showdown — Evaluation Report",
        f"*Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*",
        f"*Mode: {'Offline Mock Mode' if use_mock else 'Live API Mode (GPT-4o-mini vs Gemini 2.5 Flash)'}*\n",
        "---",
    ]

    for item in prompts:
        pid = item["id"]
        print(f"Running {pid}: {item['category']}...")

        if use_mock:
            oa_text, oa_time = query_mock(pid, "OpenAI")
            gem_text, gem_time = query_mock(pid, "Gemini")
        else:
            oa_text, oa_time = query_openai(item["prompt"])
            gem_text, gem_time = query_gemini(item["prompt"])

        lines.extend(
            [
                f"\n## {pid}: {item['category']}",
                f"**Prompt Strategy:** {item['strategy']}",
                f"> **Prompt:** `{item['prompt']}`\n",
                "| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |",
                "| :--- | :--- | :--- |",
                f"| **Latency** | {oa_time}s | {gem_time}s |",
                f"| **Word Count** | {len(oa_text.split())} words | {len(gem_text.split())} words |\n",
                "### OpenAI Response",
                f"{oa_text}\n",
                "### Google Gemini Response",
                f"{gem_text}\n",
                "---",
            ]
        )

    report_content = "\n".join(lines)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)

    print(f"\nShowdown complete! Report saved to {report_path}")
    return report_path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Run the AI Assistant Showdown benchmark."
    )
    parser.add_argument(
        "--mock",
        action="store_true",
        help="Run with built-in mock responses if API keys are unavailable.",
    )
    args = parser.parse_args()
    run_showdown(use_mock=args.mock)

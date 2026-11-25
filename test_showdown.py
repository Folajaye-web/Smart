import json
import os
import unittest
from showdown import run_showdown, query_mock


class TestShowdownAccuracy(unittest.TestCase):
    def test_prompts_meet_mission_minimum(self):
        """Mission requires at least 5 distinctive prompts."""
        with open("prompts.json", "r", encoding="utf-8") as f:
            prompts = json.load(f)
        self.assertGreaterEqual(len(prompts), 5)
        for item in prompts:
            self.assertIn("id", item)
            self.assertIn("prompt", item)

    def test_json_constraint_prompt_p5(self):
        """P5 requires valid JSON without markdown fences."""
        oa_text, _ = query_mock("P5", "OpenAI")
        gem_text, _ = query_mock("P5", "Gemini")

        oa_parsed = json.loads(oa_text)
        gem_parsed = json.loads(gem_text)

        self.assertEqual(len(oa_parsed), 3)
        self.assertEqual(len(gem_parsed), 3)
        self.assertIn("practice_task", oa_parsed[0])

    def test_chain_of_thought_math_p3(self):
        """P3 cheapest combination for 14 notebooks must arrive at $36."""
        oa_text, _ = query_mock("P3", "OpenAI")
        gem_text, _ = query_mock("P3", "Gemini")

        self.assertIn("$36", oa_text)
        self.assertIn("$36", gem_text)

    def test_report_generation(self):
        """Verify markdown report is created and non-empty."""
        report_path = run_showdown(use_mock=True)
        self.assertTrue(os.path.exists(report_path))
        with open(report_path, "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("## P1:", content)
        self.assertIn("## P5:", content)


if __name__ == "__main__":
    unittest.main()

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
WRITER = ROOT / "skills/follow-up-email-writer/scripts/write_follow_up.py"
TIMING = ROOT / "skills/follow-up-timing/scripts/plan_follow_up.py"
EXAMPLE = ROOT / "examples/application.json"


class FollowUpTests(unittest.TestCase):
    def setUp(self):
        self.record = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def invoke(self, script, source, *args):
        return subprocess.run(
            [sys.executable, "-B", str(script), str(source), *args],
            capture_output=True,
        )

    def run_record(self, script, *args, **changes):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "application.json"
            source.write_text(json.dumps({**self.record, **changes}), encoding="utf-8")
            return self.invoke(script, source, *args)

    def test_examples_are_exact(self):
        for script, expected, args in (
            (WRITER, "follow-up-email.md", []),
            (TIMING, "follow-up-timing.md", ["--as-of", "2026-12-08"]),
        ):
            with self.subTest(script=script):
                result = self.invoke(script, EXAMPLE, *args)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout, (ROOT / "examples" / expected).read_bytes())

    def test_day_after_employer_timeline_and_final_date(self):
        result = self.run_record(TIMING, "--as-of", "2026-12-08", employer_update_by="2026-12-20")
        self.assertIn(b"Suggested date: 2026-12-21", result.stdout)
        self.assertIn(b"one final check-in on 2026-12-28", result.stdout)

    def test_old_update_on_first_follow_up_day_does_not_accelerate_final(self):
        result = self.run_record(
            TIMING, "--as-of", "2026-12-08", stage="followed_up",
            employer_update_by="2026-12-08", follow_up_on="2026-12-08",
        )
        self.assertIn(b"Send one final follow-up", result.stdout)
        self.assertIn(b"Suggested date: 2026-12-15", result.stdout)

    def test_applied_and_interview_communications_stay_distinct(self):
        data = {"stage": "interviewed", "interview_on": "2026-12-08", "contact_name": "Jordan"}
        thanks = self.run_record(WRITER, **data)
        self.assertIn(b"Subject: Thank you for the Product Analyst interview", thanks.stdout)
        self.assertIn(b"Hi Jordan,", thanks.stdout)
        timing = self.run_record(TIMING, "--as-of", "2026-12-08", **data)
        self.assertIn(b"Action: Send an interview thank-you", timing.stdout)
        self.assertIn(b"no earlier than 2026-12-15", timing.stdout)
        status = self.run_record(WRITER, interview_thanks_sent=True, **data)
        self.assertIn(b"Could you share any update on next steps?", status.stdout)

    def test_stop_conditions(self):
        for override in (
            {"status": "closed"},
            {"status": "declined"},
            {"status": "withdrawn"},
            {"contact_allowed": False},
            {"final_follow_up_sent": True},
        ):
            with self.subTest(override=override):
                self.assertEqual(self.run_record(WRITER, **override).returncode, 2)
                timing = self.run_record(TIMING, "--as-of", "2026-12-08", **override)
                self.assertIn(b"Action: Stop\nSuggested date: None", timing.stdout)

    def test_offer_extension_requires_confirmed_dates_and_reason(self):
        data = {
            "stage": "offer_deadline", "offer_deadline": "2026-12-10",
            "requested_deadline": "2026-12-14",
            "extension_reason": "I’d like time to review the written terms.",
        }
        draft = self.run_record(WRITER, "--as-of", "2026-12-08", **data)
        self.assertIn(b"Could I respond by 2026-12-14 instead?", draft.stdout)
        self.assertEqual(self.run_record(WRITER, **data).returncode, 2)
        self.assertEqual(self.run_record(WRITER, "--as-of", "2026-12-10", **data).returncode, 2)
        timing = self.run_record(TIMING, "--as-of", "2026-12-10", **data)
        self.assertIn(b"Action: Confirm the current deadline", timing.stdout)

    def test_rejects_bad_chronology(self):
        for script in (WRITER, TIMING):
            result = self.run_record(
                script, "--as-of", "2026-12-08", stage="followed_up", follow_up_on="2026-11-30",
            )
            self.assertEqual(result.returncode, 2)
            self.assertIn(b"follow_up_on", result.stderr)
            self.assertNotIn(b"Traceback", result.stderr)

    def test_input_validation_and_length(self):
        for override in (
            {"role": None},
            {"role": "[Job title]"},
            {"sender_name": "Name\nBcc: other"},
            {"company": "candidate " * 120},
            {"contact_allowed": "false"},
        ):
            with self.subTest(override=override):
                result = self.run_record(WRITER, **override)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
                self.assertNotIn(b"Traceback", result.stderr)

    def test_bad_json_and_invalid_utf8_report_plain_errors(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "bad.json"
            for data in (b"{", b"[]", b"\xff"):
                source.write_bytes(data)
                for script in (WRITER, TIMING):
                    args = ("--as-of", "2026-12-08") if script == TIMING else ()
                    result = self.invoke(script, source, *args)
                    self.assertEqual(result.returncode, 2)
                    self.assertIn(b"Error:", result.stderr)
                    self.assertNotIn(b"Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()

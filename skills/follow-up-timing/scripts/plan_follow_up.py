"""Plan the next manual action for one recorded application. Uses calendar dates."""

import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import sys


STAGES = ("applied", "interviewed", "followed_up", "offer_deadline")
STATUSES = ("open", "closed", "declined", "withdrawn")
DEFAULT_WAIT = timedelta(days=7)
ONE_DAY = timedelta(days=1)


def read_application(path):
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(record, dict):
        raise ValueError("application must be a JSON object")
    return record


def iso_date(value, field):
    if not isinstance(value, str):
        raise ValueError(f"{field} must use YYYY-MM-DD")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError(f"{field} must use YYYY-MM-DD") from error
    if parsed.isoformat() != value:
        raise ValueError(f"{field} must use YYYY-MM-DD")
    return parsed


def flag(record, field, default):
    value = record.get(field, default)
    if type(value) is not bool:
        raise ValueError(f"{field} must be true or false")
    return value


def event_date(record, field, applied, as_of):
    event = iso_date(record.get(field), field)
    if event < applied or event > as_of:
        raise ValueError(f"{field} must be between applied_on and --as-of")
    return event


def status_date(event, expected):
    if expected is not None and expected >= event:
        return expected + ONE_DAY, "This checks in after the employer’s stated update date."
    return (
        event + DEFAULT_WAIT,
        "This uses a seven-calendar-day default when no current employer update date is recorded.",
    )


def recommend(record, as_of):
    stage = record.get("stage")
    if stage not in STAGES:
        raise ValueError("stage must be applied, interviewed, followed_up or offer_deadline")
    status = record.get("status", "open")
    if status not in STATUSES:
        raise ValueError("status must be open, closed, declined or withdrawn")
    contact_allowed = flag(record, "contact_allowed", True)
    final_sent = flag(record, "final_follow_up_sent", False)
    if status != "open":
        return "Stop", None, "No further outreach for a closed, declined or withdrawn application."
    if not contact_allowed:
        return "Stop", None, "Honor the employer’s instruction to avoid follow-up."
    if final_sent:
        return "Stop", None, "Wait for a reply after your final follow-up."

    applied = iso_date(record.get("applied_on"), "applied_on")
    if applied > as_of:
        raise ValueError("applied_on cannot be after --as-of")
    expected = None
    if record.get("employer_update_by") is not None:
        expected = iso_date(record["employer_update_by"], "employer_update_by")
        if expected < applied:
            raise ValueError("employer_update_by cannot be before applied_on")

    if stage == "offer_deadline":
        deadline = iso_date(record.get("offer_deadline"), "offer_deadline")
        if deadline < applied:
            raise ValueError("offer_deadline cannot be before applied_on")
        if as_of >= deadline:
            return (
                "Confirm the current deadline", None,
                "The deadline is today or has passed. Check the exact time and the employer’s instructions.",
            )
        return (
            "Request an extension", as_of,
            f"Ask before {deadline} if you need more time. The original deadline applies until the employer confirms a change.",
        )

    if stage == "interviewed":
        event = event_date(record, "interview_on", applied, as_of)
        if not flag(record, "interview_thanks_sent", False):
            detail = "Aim to send it within 24 hours of the interview. Check the interview time."
            if as_of > event + ONE_DAY:
                detail = "The usual 24-hour window has passed. Consider a brief thank-you now if appropriate."
            check_in, _ = status_date(event, expected)
            return (
                "Send an interview thank-you",
                as_of,
                f"{detail} For a separate status update, check in no earlier than {max(as_of + ONE_DAY, check_in)} if still waiting.",
            )
    elif stage == "followed_up":
        event = event_date(record, "follow_up_on", applied, as_of)
        if expected == event:
            expected = None
    else:
        event = applied

    due, reason = status_date(event, expected)
    suggested = max(as_of, due)
    if stage == "followed_up":
        return (
            "Send one final follow-up",
            suggested,
            reason + " Confirm the role is still open. After this message, wait for a reply.",
        )
    final_date = suggested + DEFAULT_WAIT
    return (
        "Send a status follow-up",
        suggested,
        f"{reason} If sent on {suggested} and still unanswered, consider one final check-in on {final_date} while the role remains open. Then wait for a reply.",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("application", type=Path)
    parser.add_argument("--as-of", required=True, help="Local calendar date in YYYY-MM-DD")
    args = parser.parse_args()
    try:
        record = read_application(args.application)
        as_of = iso_date(args.as_of, "--as-of")
        action, when, reason = recommend(record, as_of)
        print(f"Action: {action}\nSuggested date: {when if when is not None else 'None'}\nNext step: {reason}")
    except (OSError, ValueError, RecursionError, UnicodeError, OverflowError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

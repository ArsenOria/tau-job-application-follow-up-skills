"""Draft a short message from one documented application. Uses no external services."""

import argparse
from datetime import date
import json
from pathlib import Path
import re
import sys


STAGES = ("applied", "interviewed", "followed_up", "offer_deadline")
STATUSES = ("open", "closed", "declined", "withdrawn")
SUBJECT_LIMIT = 90
BODY_LIMIT = 130
CONTROL = re.compile(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]")
PLACEHOLDER = re.compile(r"\[[^\]]+\]|<[^>]+>|(?:TBD|UNKNOWN|N/A|TODO)", re.I)


def read_application(path):
    record = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(record, dict):
        raise ValueError("application must be a JSON object")
    return record


def one_line(record, field, required=False):
    value = record.get(field)
    if value is None and not required:
        return None
    if not isinstance(value, str) or not value.strip() or CONTROL.search(value):
        raise ValueError(f"{field} must be a nonempty single-line string")
    value = value.strip()
    if PLACEHOLDER.fullmatch(value):
        raise ValueError(f"{field} needs a confirmed value")
    return value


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


def draft(record, as_of):
    stage = record.get("stage")
    if stage not in STAGES:
        raise ValueError("stage must be applied, interviewed, followed_up or offer_deadline")
    status = record.get("status", "open")
    if status not in STATUSES:
        raise ValueError("status must be open, closed, declined or withdrawn")
    contact_allowed = flag(record, "contact_allowed", True)
    final_sent = flag(record, "final_follow_up_sent", False)
    if status != "open" or not contact_allowed:
        raise ValueError("follow the employer's instructions and keep this application closed to outreach")
    if final_sent:
        raise ValueError("the final follow-up was already sent; wait for a reply")

    role = one_line(record, "role", required=True)
    company = one_line(record, "company", required=True)
    sender = one_line(record, "sender_name", required=True)
    contact = one_line(record, "contact_name")
    applied = iso_date(record.get("applied_on"), "applied_on")
    if as_of is not None and applied > as_of:
        raise ValueError("applied_on cannot be after --as-of")
    greeting = f"Hi {contact}," if contact else "Hello hiring team,"
    subject = f"Follow-up on my {role} application"
    close = "Thank you for your time."

    if stage == "applied":
        message = (
            f"I applied for the {role} role at {company} on {applied}. "
            "I’m still interested in the position. Is there an update on the hiring timeline? "
            "I’d be glad to provide any additional information."
        )
    elif stage == "interviewed":
        interview = iso_date(record.get("interview_on"), "interview_on")
        if interview < applied or (as_of is not None and interview > as_of):
            raise ValueError("interview_on must be on or after applied_on and no later than --as-of")
        if flag(record, "interview_thanks_sent", False):
            message = (
                f"I appreciated the chance to interview for the {role} role at {company} on {interview}. "
                "I’m still interested. Could you share any update on next steps?"
            )
        else:
            subject = f"Thank you for the {role} interview"
            message = (
                f"Thank you for taking the time to interview me for the {role} role at {company} on {interview}. "
                "I appreciated learning about the role and remain interested in the opportunity."
            )
            close = None
    elif stage == "followed_up":
        previous = iso_date(record.get("follow_up_on"), "follow_up_on")
        if previous < applied or (as_of is not None and previous > as_of):
            raise ValueError("follow_up_on must be on or after applied_on and no later than --as-of")
        message = (
            f"I’m checking in once more about the {role} application I sent to {company} on {applied}. "
            f"I last followed up on {previous}. If the role is still open, could you share any update? "
            "I appreciate your consideration."
        )
        close = None
    else:
        deadline = iso_date(record.get("offer_deadline"), "offer_deadline")
        requested = iso_date(record.get("requested_deadline"), "requested_deadline")
        reason = one_line(record, "extension_reason", required=True)
        if as_of is None:
            raise ValueError("offer_deadline drafts require --as-of YYYY-MM-DD")
        if deadline < applied or as_of >= deadline or requested <= deadline:
            raise ValueError("request a later response date before the confirmed offer deadline")
        subject = f"Request for more time to review the {role} offer"
        message = (
            f"Thank you for offering me the {role} role at {company}. "
            f"The current response deadline is {deadline}. "
            f"Could I respond by {requested} instead? {reason}"
        )
        close = "I appreciate your consideration."

    body = "\n\n".join(part for part in (greeting, message, close, f"Best,\n{sender}") if part)
    if len(subject) > SUBJECT_LIMIT or len(body.split()) > BODY_LIMIT:
        raise ValueError(f"shorten the supplied facts to fit {SUBJECT_LIMIT} subject characters and {BODY_LIMIT} body words")
    return f"Subject: {subject}\n\n{body}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("application", type=Path)
    parser.add_argument("--as-of", help="Supply YYYY-MM-DD when drafting before an offer deadline")
    args = parser.parse_args()
    try:
        application = read_application(args.application)
        as_of = iso_date(args.as_of, "--as-of") if args.as_of is not None else None
        print(draft(application, as_of))
    except (OSError, ValueError, RecursionError, UnicodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

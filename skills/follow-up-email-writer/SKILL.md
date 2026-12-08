---
name: follow-up-email-writer
description: Draft a job application follow-up email, interview thank-you, final check-in or offer deadline extension from the applicant's confirmed facts.
---

# Follow-up email writer

Use when the applicant wants a subject and short message about an application already in progress.

1. Read the applicant's local JSON record, or collect the confirmed facts using the [application record reference](references/drafting.md).
2. Ask for any missing required fact. Use the neutral greeting when the contact is unknown. Use `--as-of YYYY-MM-DD` for offer extension requests.
3. Run the bundled `scripts/write_follow_up.py APPLICATION.json` with Python 3.9 or later. Return the complete output. Give the applicant the original date and role wording to review before they send it.

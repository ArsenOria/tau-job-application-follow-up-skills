---
name: follow-up-timing
description: Decide when to follow up after a job application, interview or unanswered message, and plan a request before an offer deadline.
---

# Follow-up timing

Use when the applicant asks when to contact an employer about an existing application.

1. Read the local application record and confirm the local calendar date for `--as-of`. Ask for an exact date if the user gives relative timing.
2. Check any employer directions, recorded stage and previous outreach. Follow the [timing reference](references/timing.md) for the input fields.
3. Run the bundled `scripts/plan_follow_up.py APPLICATION.json --as-of YYYY-MM-DD` with Python 3.9 or later and return the complete output. The applicant reviews the employer's current instructions and handles any outreach.

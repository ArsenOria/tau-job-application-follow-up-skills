# Follow-up timing inputs and defaults

Supply one UTF-8 JSON application record and an explicit `--as-of YYYY-MM-DD` date in your time zone. `stage` and `applied_on` are required for an open application. Record dates as YYYY-MM-DD.

| Stage | Additional fields | Suggested action |
| --- | --- | --- |
| `applied` | Optional `employer_update_by` | Consider a brief status check-in |
| `interviewed` | `interview_on`, optional `interview_thanks_sent` (defaults to false) and `employer_update_by` | Send a thank-you, or use the status timing if a thank-you was already sent |
| `followed_up` | `follow_up_on`, the actual date of the unanswered first message. Optional `employer_update_by` after that message. | Consider one final brief status check-in if the role is still open |
| `offer_deadline` | `offer_deadline` from the offer | If more time is needed, request it before the deadline |

The planner suggests the day after a current employer update date, or seven calendar days after the relevant event when there is no current promised date. Seven days is this skill's default within the one-to-two-week window Indeed suggests after applying. The spacing between messages is a planning choice, and employer directions take priority. If a first check-in is sent on the suggested date, the report also shows a provisional date for one final check-in. Record the actual sent date and rerun before following through.

Berkeley recommends sending an interview thank-you within 24 hours. The input has only a date, so the report sets a calendar day and leaves the exact hour to the applicant. Treat an offer deadline's exact time and time zone as authoritative. If the recorded deadline is today or has passed, verify it before acting.

Set `status` to `closed`, `declined` or `withdrawn`, or set `contact_allowed` to false, to stop. After a final check-in, set `final_follow_up_sent` to true and wait. If you receive a reply, have a new interview or receive an offer, update the record and reset the flag for the new stage. Confirm whether you already sent a thank-you for the current interview before choosing the interview action.

- [Indeed on the first and final application follow-ups](https://www.indeed.com/career-advice/finding-a-job/follow-up-on-job-application)
- [Berkeley Career Engagement on interview thank-yous and expected timelines](https://career.berkeley.edu/prepare-for-success/interviewing/)
- [Berkeley Career Engagement on responding before an offer deadline](https://career.berkeley.edu/find-opportunities/negotiating-offers/decision-time/)

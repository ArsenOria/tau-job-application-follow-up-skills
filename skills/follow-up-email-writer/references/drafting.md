# Follow-up draft inputs

Supply a UTF-8 JSON object for one existing application. Required for every draft are `role`, `company`, `sender_name`, `applied_on` and `stage`. Dates use YYYY-MM-DD. `contact_name` is optional. Omit it if you do not know whom to address.

| Stage | Additional facts | Draft |
| --- | --- | --- |
| `applied` | None | A brief question about the current hiring timeline |
| `interviewed` | `interview_on`. Optional `interview_thanks_sent` boolean, default false. | A thank-you, or a status check-in if you already thanked them |
| `followed_up` | `follow_up_on`, the date of the first unanswered check-in | One final check-in to consider if the role is still open |
| `offer_deadline` | `offer_deadline`, a later `requested_deadline`, and an `extension_reason` as one complete sentence. Pass `--as-of YYYY-MM-DD`. | A request for an extension of a confirmed offer deadline |

`status` defaults to `open` when omitted. Set it to `closed`, `declined` or `withdrawn` to prevent further drafts. Set `contact_allowed` to false if the employer asks applicants to avoid follow-ups. Set `final_follow_up_sent` to true after your last unanswered check-in in the current stage. After a reply, new interview or offer, update the stage and reset the flag. Confirm `interview_thanks_sent` for the current interview. Check the portal, current posting, and employer instructions before relying on an open status.

The draft preserves recorded company, role, dates and names. The subject limit of 90 characters and body limit of 130 words are editing guidelines built into this skill. Shorten long input instead of truncating the draft, and confirm any shortened role name remains accurate. Copy only the body into the email body field. Confirm the recipient and current status. Use the offer deadline and requested extension for the company in this record. For a deadline today or in the past, check the exact time and the employer’s instructions before acting.

- [Indeed on following up after an application](https://www.indeed.com/career-advice/finding-a-job/follow-up-on-job-application)
- [Berkeley Career Engagement on interview follow-ups](https://career.berkeley.edu/prepare-for-success/interviewing/)
- [Berkeley Career Engagement on requesting an offer extension](https://www.career.berkeley.edu/find-opportunities/negotiating-offers/evaluate-offer/)

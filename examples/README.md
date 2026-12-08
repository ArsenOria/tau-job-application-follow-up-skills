# Job application follow-up examples

The examples use a fictional application for a Product Analyst role at Juniper Metric. The GIF illustrates other employers. Those employers are shown as examples and are not Tau customers.

| Workflow | Input | Exact output | Claude Code run |
| --- | --- | --- | --- |
| Draft a follow-up email | [Application record](application.json) | [Email draft](follow-up-email.md) | [Raw answer](real-run-follow-up-email-writer.md) |
| Plan follow-up timing | [Application record](application.json) and the reference date | [Timing plan](follow-up-timing.md) | [Raw answer](real-run-follow-up-timing.md) |

From the repository root, run:

```sh
python3 skills/follow-up-email-writer/scripts/write_follow_up.py examples/application.json
python3 skills/follow-up-timing/scripts/plan_follow_up.py examples/application.json --as-of 2026-12-08
```

The timing example uses a fixed date so the result remains reproducible. For the December 1 application, it suggests a first check-in on December 8, followed by one final check-in on December 15 if you sent the first message on schedule, received no reply and the role remains open. Check the draft, its timing and the employer's instructions before sending it yourself.

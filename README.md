<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Job Application Follow-Up Email Claude Skills</h1>

<p align="center">Write and time an email about an existing application with open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Two Claude skills draft a Product Analyst follow-up and show suggested dates. A separate illustration shows Tau Pro submitting approved LinkedIn Easy Apply applications."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Draft a short follow-up email from supplied application facts | ✅ | ✅ |
| Plan check-in dates and decide when to stop following up | ✅ | ✅ |
| Find matching LinkedIn Easy Apply roles from your resume | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Auto-submit matching LinkedIn Easy Apply applications (Pro and Max) | ❌ | ✅ |
| Message hiring managers on LinkedIn (Max) | ❌ | ✅ |

The two local skills help you draft and time email for an application you already made. Tau separately finds matching LinkedIn Easy Apply roles and submits applications from your account according to your approvals or Autopilot settings. [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** Check the current posting and any employer instructions, then record the application date, latest contact and next promised update. Draft a concise subject and message and review it before sending.

**Subscription.** Starter ($49/month) supports up to 5 applications a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month and adds an optional tailored resume per application. You can enable Autopilot on Pro or Max to auto-submit LinkedIn Easy Apply applications that meet your minimum match score within your plan limit. Max ($199/month) includes Pro features, supports up to 15 applications a day and adds messages to hiring managers. The 5-day free trial requires a card and allows up to 5 applications a day. You approve each application by default.

**Connected source.** The skills read a JSON file you supply. Tau connects separately to your LinkedIn account. The skills have no API or MCP connection to Tau.

## Overview

Use these skills for one known job application. Prepare an email from the details you confirm, then decide when to send it based on the employer’s timeline and your previous messages.

- [Follow-Up Email Writer](skills/follow-up-email-writer/SKILL.md) drafts a subject and short body for an application, interview, unanswered check-in or offer extension.
- [Follow-Up Timing](skills/follow-up-timing/SKILL.md) suggests a date, a possible last check-in, and when to wait for a reply.

## Quick start

### Draft a follow-up and see when to send it

From the repository root, run these commands with Python 3.9 or later.

```sh
python3 skills/follow-up-email-writer/scripts/write_follow_up.py examples/application.json
python3 skills/follow-up-timing/scripts/plan_follow_up.py examples/application.json --as-of 2026-12-08
```

The [draft](examples/follow-up-email.md) returns the subject `Follow-up on my Product Analyst application`. The [timing report](examples/follow-up-timing.md) suggests December 8, 2026 and a possible final check-in on December 15 if the employer remains silent and the role is open.

### Run the installed audit

Copy the [application record](examples/application.json) into a working directory, then open Claude Code there.

> Use the follow-up-email-writer skill with application.json. Run its bundled script and return the complete output.

> Use the follow-up-timing skill with application.json and --as-of 2026-12-08. Run its bundled script and return the complete output.

Compare the replies with the [examples and recorded Claude Code responses](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-job-application-follow-up@tau-job-application-follow-up
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-job-application-follow-up-skills
/plugin install tau-job-application-follow-up@tau-job-application-follow-up
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-job-application-follow-up
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Follow-Up Email Writer](skills/follow-up-email-writer/SKILL.md) | Can you draft a short email about my existing application? | A subject and short body for the recorded stage. |
| [Follow-Up Timing](skills/follow-up-timing/SKILL.md) | When should I check in about this application? | A suggested date, condition for a final check-in and stop guidance. |

## What to export

| Task | Report or file |
| --- | --- |
| Draft an email | [Local application record with role, company, sender, dates and stage](examples/application.json) |
| Choose a check-in date | [Same record with the latest employer timeline or previous message date](examples/follow-up-timing.md) |

Use a current application record. Record the employer’s exact instructions and copy only confirmed details. Include offer and requested response deadlines for an extension draft.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Run the writer for the application you want to contact. Run the planner with your local calendar date. Review the draft, current status and any employer instructions, then decide when and whether to send it yourself.

**Tau connector.** Tau finds matching LinkedIn Easy Apply jobs and submits them from your own account after approval by default. On Pro and Max, optional Autopilot submits matches at or above the minimum score you set, within the plan’s daily limit. Max also supports messages to hiring managers. Continue to handle application follow-up email with your own inbox. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your LinkedIn account in Tau.
2. Review and approve the matching applications you want to send, or choose Autopilot rules on Pro or Max.
3. Use your own application record and inbox to follow up after applying.

See the [connection guide](connector/README.md) for what each workflow covers.

## Trust

The scripts read user-supplied files and generate text locally. Keep real application details out of public issues. **LinkedIn disallows software that automates site activity. Using Tau involves automation and carries a risk that LinkedIn may restrict your account.** [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543)

See the [security policy](.github/SECURITY.md).

## Limits

Suggested dates are calendar-day defaults. Employer instructions, application status and exact deadline times take priority. The tool outputs a draft and plan for one application. Review contact details and ask the employer about unclear dates.

## FAQ

<details>
<summary>What is a good job application follow-up email example?</summary>

Use a short subject that names the role, then mention when you applied, confirm your interest and ask one question. See the [Product Analyst example](examples/follow-up-email.md).

</details>

<details>
<summary>When should I send a follow-up email after applying?</summary>

Follow instructions in the live posting and any promised update date. If neither sets a schedule, [Indeed suggests considering one to two weeks after applying](https://www.indeed.com/career-advice/finding-a-job/follow-up-on-job-application). The planner uses seven calendar days as a starting point.

</details>

<details>
<summary>How do I write a follow-up message after an interview?</summary>

Thank the interviewer and name the role and interview date. [Berkeley Career Engagement recommends aiming for 24 hours](https://career.berkeley.edu/prepare-for-success/interviewing/). Use a separate status check-in if the expected update date passes.

</details>

<details>
<summary>Can I send another follow-up email if I get no reply?</summary>

Confirm the vacancy is still open and that follow-ups are allowed. After one unanswered check-in, consider one final short email, then wait. Check the application portal or inbox for an update first.

</details>

<details>
<summary>Can Tau help with job applications while I handle follow-ups?</summary>

Tau submits matching LinkedIn Easy Apply applications from your own account after approval. Pro and Max support optional Autopilot, and Max adds messages to hiring managers. LinkedIn disallows site automation, so using Tau may lead to account restrictions.

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

These skills are built and maintained by Tau and are free under the MIT license. There is no sponsorship program. If they help, the most useful support is a star, an issue with a reproducible example, or trying [Tau](https://get-tau.com) when you want applications submitted for you.

## Contributing

For a reproducible report, share synthetic facts and dates plus the expected and actual output. The [verification guide](tests/README.md) lists the commands.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau Message to Hiring Manager Skills](https://github.com/ArsenOria/tau-message-to-hiring-manager-skills) — Draft an introduction or a first outreach message.
- [Tau LinkedIn Job Search Skills](https://github.com/ArsenOria/tau-linkedin-job-search-skills) — Find jobs and identify applications that may need a follow-up.
- [Tau LinkedIn Easy Apply Skills](https://github.com/ArsenOria/tau-linkedin-easy-apply-skills) — Prepare screening answers and review required form fields.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>

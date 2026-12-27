# App Legal Risk Check

[Deutsch](README.de.md) · [Instructions](SKILL.md) · [German/EU sources](references/german-law.md) · [Privacy](references/privacy.md) · [License](LICENSE)

A project-aware Codex skill for auditing, drafting, implementing and testing legal pages and privacy controls. It follows actual product content, data access, providers and deployment settings, checks current primary sources and separates technical evidence from legal judgment. Germany and the EU are the main focus. The original six checks remain available for audience, fonts, replay, email, subscriptions and uploads.

## Use

- Audit only — “Use $app-legal-risk-check to review this service under current German law. Do not edit files. Map actual data flows and report evidence and gaps.”
- Implementation — “Use $app-legal-risk-check to create and integrate every applicable German and English legal page and control in this project. Check current law, test actual behavior with synthetic data, flag missing operator decisions and do not publish.”

Supply the repository, target markets, intended deployment and approved operator facts if available. The agent should discover everything else it safely can. It must not infer a publishable address, contractual term or transfer mechanism. Incomplete sections stay in private drafts. High-risk or disputed legal conclusions require qualified review.

Every open issue, including an unrun test, receives a [practical recommendation](references/remedies.md), implementation steps, responsible role, interim option and acceptance test. Audit-only requests receive the same advice without edits. The offline checker also emits recovery hints without printing submitted record values.

## What this fork adds

- A [project inventory](references/inventory.md) that follows features, access permissions and providers through to data deletion.
- 18 baseline decisions and [project-specific pages](references/pages.md) such as an Impressum, privacy notice and withdrawal information where applicable.
- Checks against source code, configuration and observed behavior. For example, if an address is missing, the skill recommends confirming the operator’s details, rejecting placeholders in production builds and testing every language version.

## Install from this fork

For a fresh install in the default Codex skills directory on macOS or Linux, run the command below. If you already have a copy, preserve any local changes and keep only one installation active.

```sh
git clone https://github.com/RNT56/app-legal-risk-check.git "$HOME/.codex/skills/app-legal-risk-check"
```

Restart Codex and invoke `$app-legal-risk-check`.

## Local tests

The helper scripts use Python 3.10+ and the standard library. They send no data. Run these commands from the skill directory. Replace `BUILD_IDENTIFIER` with the actual build under review. The `--init` command prints a blank record to standard output. Save it outside the repository and fill in the evidence before running the last command.

    python3 -B scripts/test_check_release.py
    python3 scripts/check_release.py --init --revision BUILD_IDENTIFIER
    python3 scripts/check_release.py /private/path/review.json --revision BUILD_IDENTIFIER

See [verification](references/verification.md) for private records and exit codes. A passing result means only that the supplied evidence is structurally consistent. The agent must inspect the project, check current sources, write native pages and examine actual runtime behavior. The skill does not publish on its own or offer a guarantee of legal compliance.

Based on [MartinGeltl21/app-legal-risk-check](https://github.com/MartinGeltl21/app-legal-risk-check). Original MIT notice retained.

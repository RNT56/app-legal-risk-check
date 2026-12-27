# Verification and evidence

Run only authorized checks. For an audit use read-only inspection. For implementation verify in isolated local or preview builds, then distinguish separately observed public results. Use the project's supported mobile/desktop browsers, native devices and accessibility checks where available. Do not probe a live application's private endpoints or submit real notices.

## What to check

- Inventory every public and signed-in path, role and locale. Check visible links from the user journey, deep link, reload, language switch, correct status, title, matching content, no disguised home fallback, navigation, keyboard, screen reader, zoom, narrow layout, dark mode and error paths. Include blocked scripts and refusal of optional choices. Check public legal URLs without authentication. A health endpoint or HTTP 200 alone proves little.
- Test missing, partial and malformed configuration, stale cache, placeholder name/address and an untranslated section. A bad fixture must fail the release check. Verify no private fields, debug values, tracking or copied third-party identities leak into the page.
- With a fresh browser context record sanitized destinations, storage, request categories and triggers during initial load, refusal, partial and full consent, withdrawal and repeat navigation. Compare server-side forwarding, email queues, SDKs and provider settings. Check for tracking before choice or after revocation. Test privacy tools and deletion against fixtures, including an allowed retention exception. Avoid storing actual addresses, secrets, cookies, full URLs with identifiers, or raw traces.
- For checkout exercise one-off, recurring, trial, renewal, order failure, partial withdrawal, cancellation, duplicate submission, expiry, confirmation, and provider state in the sandbox as applicable. Test consent and controls with keyboard and touch, not just DOM presence. For uploads or AI check recipient changes, private versus public exposure, rights and deletion. Do not claim unavailable checks passed.
- Separate a deployment's service availability, public content checks and legal assessment. A failing notice should alert a person, not automatically restart a server or rewind a database.

## Offline evidence check

The checker pairs each group of failures with a NEXT hint. Use these as starting points. For each unresolved item in the project or the record, follow [Practical remedies](remedies.md) and give a tailored recommendation. The helper cannot see the code or private decision behind an index. Match the index to the record locally. Never paste private values into public logs. A recommendation by itself cannot clear a blocker.

For implementation, keep a separate JSON file per project, environment and revision in a private, ignored working directory. Generate it from the review and actual test outputs. Use the same route identifiers across languages. This is a private index, not a document to publish. Run the helper from this skill's directory with Python 3.10+.

    python3 scripts/check_release.py --init --revision ACTUAL_REVISION
    python3 scripts/check_release.py /private/path/review.json --revision ACTUAL_REVISION

The first command prints a blank, blocked starting record to stdout. Capture it only in a new private file. The second command validates an existing review. Reuse shared evidence references where multiple decisions genuinely follow from one verified fact. For a small site keep the ledger brief. A partial record is useful when it accurately lists blockers. Do not spend time populating a passing record for an incomplete draft.

For an applicable privacy decision link each flow to a tested notice listed by that decision. A link to an imprint alone cannot demonstrate privacy coverage. Associate additional controls with the relevant decisions.

Obtain the expected revision from the build or reviewed tree independently of the record. Include uncommitted changes in the identifier using a content digest. Exit 0 means the supplied record passes consistency checks only. Exit 1 means missing, stale or failed evidence. Exit 2 means invalid input. The helper has no network access code and does not read other files, obtain approvals, confirm the authority of sources or verify the truth of assertions. A reviewer must inspect original evidence. Never fabricate a value to pass. If Python is unavailable, perform the same checks manually and disclose the unrun helper.

Required JSON fields are as follows. Use plain strings for evidence references and lists for plural fields. Omit unknown values or mark unknown decisions. Any gaps remain blocking. Never enter private evidence itself. Diagnostic output uses indices.

- `project`, `revision`, `environment` are non-empty strings. `locales` is the complete list of supported locale codes for that release. `reviewed` is today's local date YYYY-MM-DD. `blockers` is an explicit array of unresolved items. Only an empty list clears it.
- `sources` is a nonempty array. Each item has a unique `id`, a checked official HTTPS `url`, `provision`, `checked` date matching the review date and `effective` with the applicable version or transition rationale. Do not mark an inaccessible text checked.
- `decisions` is a map. Include all keys below. Each value has `status` of `applies`, `na` or `unknown`, a `reason`, `evidence` reference and `sources` listing source IDs. Applicable decisions must also identify at least one tested `surfaces` ID. For internal-only duties use a control record rather than a fictional public page. Add further project-specific keys freely.

      identity editorial privacy device age fonts replay marketing subscriptions uploads
      contracts withdrawal termination disputes accessibility ai platform sector

- `flows` is an array, one entry per inventory flow. Each entry has a unique `id`, `purpose`, `evidence`, `basis`, `recipients`, `retention`, `transfers`, `access` and tested `surfaces` IDs. The strings can be references to reviewed ledger sections. Explain a genuine absence. No flows requires `no_flows_reason` and an inapplicable privacy decision.
- `surfaces` is an array of unique IDs, one per page or control. Each object has `id`, `kind` (web, native or control), and `checks`. For web/native provide one check per locale with `locale`, `observed_locale`, `expected_heading`, `heading`, `content` (redacted rendered main text, retaining any placeholder or failure markers), `evidence` and `passed` boolean. Web also needs numeric `status`, `expected_path` and observed final `path`. Use a consistent canonical path including any locale query. For a control supply one check with `passed` and `evidence` after testing all relevant roles, states and languages. Never replace a public page with a control entry. For no applicable surfaces give `no_surfaces_reason`.
- `review` has nonempty reference strings for `coverage`, `operator_facts`, `law`, `runtime` and `copy_parity`. Link each to actual reviewed evidence, or give an explicit limitation in blockers. These references are not digital signatures or operator approval. Have a separate human review the publication decision.

For the exact format see the synthetic fixture in [the checker tests](../scripts/test_check_release.py). Never copy fixture values into the review. Compare the record against the app's independently enumerated routes, enabled features and locales. Rerun after changes. Treat the same-day date check as a conservative local convention for a fresh release review, not a statutory deadline.

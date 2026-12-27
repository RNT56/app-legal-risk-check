#!/usr/bin/env python3
"""Check consistency of one private, redacted app review. Never certify legal compliance."""
import argparse
import datetime
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import urlsplit

DECISIONS = frozenset("""identity editorial privacy device age fonts replay marketing subscriptions
uploads contracts withdrawal termination disputes accessibility ai platform sector""".split())
MISSING = {"", "-", "unknown", "unverified", "offen", "unbekannt", "ungeprüft",
           "pending", "none", "tbc", "tbd", "todo", "n/a", "null", "placeholder"}
PLACEHOLDER = re.compile(
    r"\b(?:todo|tbd|tbc|lorem ipsum|platzhalter|musterstraße|musterstrasse|max mustermann|"
    r"interim notice|vorläufige angaben|diese angaben stehen noch|diese angaben stehen derzeit|"
    r"postanschrift derzeit nicht angegeben|postal address currently unavailable|"
    r"these details are (?:pending confirmation|currently unavailable)|"
    r"example\.(?:org|net|com)|[\w.-]+\.example)\b|"
    r"\[(?:[^\]]{0,80}(?:eintragen|missing|ergänzen)|name|address|adresse|anschrift|firma|company)\]|"
    r"\{\{[^}]+\}\}|\$\{[^}]+\}", re.I)


def normalized(value):
    return " ".join(unicodedata.normalize("NFKC", value).split())


def good(value):
    return isinstance(value, str) and normalized(value).casefold() not in MISSING


def unique_list(values):
    return (isinstance(values, list) and bool(values)
            and all(good(x) for x in values) and len(values) == len(set(values)))


def start_record(revision):
    """Produce a deliberately incomplete scaffold with no attested checks."""
    return {
        "project": "", "environment": "", "revision": revision, "reviewed": "",
        "locales": [], "blockers": ["Initial inventory and review incomplete"],
        "review": {key: "" for key in ("coverage", "operator_facts", "law", "runtime", "copy_parity")},
        "sources": [], "flows": [], "surfaces": [],
        "decisions": {key: {"status": "unknown", "reason": "", "evidence": "", "sources": []}
                      for key in sorted(DECISIONS)}
    }


def evaluate(doc, revision, today=None):
    today = today or datetime.date.today().isoformat()
    errors = []

    def require(ok, label):
        if not ok:
            errors.append(label)

    def fields(obj, names, at):
        for name in names.split():
            require(good(obj.get(name)), at + "." + name)

    def rows(name):
        values = doc.get(name)
        require(isinstance(values, list), name + " array required")
        found = {}
        for i, row in enumerate(values if isinstance(values, list) else []):
            at = "%s[%s]" % (name, i)
            key = row.get("id") if isinstance(row, dict) else None
            if not good(key) or key in found:
                errors.append(at + " missing or duplicate id")
                continue
            found[key] = (at, row)
        return found

    def links(obj, name, targets, at):
        values = obj.get(name)
        valid = unique_list(values) and set(values).issubset(targets)
        require(valid, at + "." + name + " missing or invalid references")
        return set(values) if valid else set()

    if not isinstance(doc, dict):
        return ["expected a JSON object"]
    fields(doc, "project revision environment", "record")
    require(good(revision) and doc.get("revision") == revision, "revision mismatch")
    require(doc.get("reviewed") == today, "fresh review date required")
    require(doc.get("blockers") == [], "blockers present or missing list")
    locales = doc.get("locales")
    require(unique_list(locales), "locales missing or duplicated")
    locales = set(locales) if unique_list(locales) else set()
    review = doc.get("review")
    fields(review if isinstance(review, dict) else {},
           "coverage operator_facts law runtime copy_parity", "review")
    sources = rows("sources")
    require(bool(sources), "sources required")
    for at, row in sources.values():
        fields(row, "url provision effective", at)
        require(row.get("checked") == today, at + " source check stale")
        try:
            url = urlsplit(row["url"] if good(row.get("url")) else "")
            require(url.scheme == "https" and url.hostname and not url.username
                    and not url.password and not re.search(r"\s", url.netloc), at + " source URL")
        except ValueError:
            errors.append(at + " malformed URL")

    surfaces = rows("surfaces")
    used = set()
    if not surfaces:
        fields(doc, "no_surfaces_reason", "record")
    for at, row in surfaces.values():
        kind = row.get("kind")
        require(kind in ("web", "native", "control"), at + " invalid kind")
        checks = row.get("checks")
        if not isinstance(checks, list) or not checks:
            errors.append(at + " no checks")
            continue
        seen = set()
        for i, test in enumerate(checks):
            label = "%s.checks[%s]" % (at, i)
            if not isinstance(test, dict):
                errors.append(label + " invalid check")
                continue
            require(test.get("passed") is True, label + " test not passed")
            fields(test, "evidence", label)
            if kind == "control":
                continue
            fields(test, "locale observed_locale heading expected_heading content", label)
            lang = test.get("locale")
            if good(lang):
                require(lang in locales and lang not in seen and test.get("observed_locale") == lang,
                        label + " wrong or duplicate locale")
                seen.add(lang)
            require(test.get("heading") == test.get("expected_heading"), label + " wrong heading")
            for key in ("heading", "content"):
                value = test.get(key)
                if good(value):
                    require(not PLACEHOLDER.search(normalized(value)), label + " incomplete text")
            if kind == "web":
                fields(test, "expected_path path", label)
                path = test.get("path")
                require(good(path) and path.startswith("/") and not path.startswith("//")
                        and path == test.get("expected_path"), label + " wrong path")
                require(type(test.get("status")) is int and test["status"] == 200,
                        label + " web status")
        if kind != "control":
            require(seen == locales, at + " locale coverage")
        else:
            require(len(checks) == 1, at + " expected one control result")

    decisions = doc.get("decisions")
    if not isinstance(decisions, dict):
        errors.append("decisions required")
        decisions = {}
    for key in sorted(DECISIONS.difference(decisions)):
        errors.append("missing decision " + key)
    for i, (name, decision) in enumerate(decisions.items()):
        at = "decisions[%s]" % i
        if not isinstance(decision, dict) or not good(name):
            errors.append(at + " invalid decision")
            continue
        fields(decision, "reason evidence", at)
        links(decision, "sources", sources, at)
        status = decision.get("status")
        require(status in ("applies", "na"), at + " undecided")
        if status == "applies":
            ids = links(decision, "surfaces", surfaces, at)
            used.update(ids)
            if name in ("identity", "privacy"):
                require(any(surfaces[k][1].get("kind") in ("web", "native") for k in ids),
                        at + " notice not tested")
        elif decision.get("surfaces"):
            errors.append(at + " inapplicable decision has surfaces")
    flows = rows("flows")
    privacy = decisions.get("privacy")
    privacy_ids = set()
    if isinstance(privacy, dict) and privacy.get("status") == "applies":
        ids = privacy.get("surfaces")
        if unique_list(ids):
            privacy_ids = {k for k in ids if k in surfaces and surfaces[k][1].get("kind") in ("web", "native")}
    if not flows:
        fields(doc, "no_flows_reason", "record")
        require(isinstance(privacy, dict) and privacy.get("status") == "na", "missing privacy flows")
    if any(key not in used for key in surfaces):
        errors.append("orphaned surface")
    for at, row in flows.values():
        fields(row, "purpose evidence basis recipients retention transfers access", at)
        linked = links(row, "surfaces", surfaces, at)
        if isinstance(privacy, dict) and privacy.get("status") == "applies":
            require(bool(privacy_ids.intersection(linked)), at + " missing privacy disclosure")
    return errors


def reject_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def invalid_number(_):
    raise ValueError("invalid number")


def remedy(error):
    """Translate a fixed diagnostic into advice without exposing input values."""
    for token, action in (
        ("blockers", "Give each open item an owner, preferred fix, safe interim action and closure test. Keep it open until verified."),
        ("revision", "Identify the built revision independently and rerun checks on that exact build. Do not relabel old results."),
        ("review date", "Refresh the inventory, law and runtime checks for this release before recording today's date."),
        ("operator_facts", "Get approved provider, contact and policy facts from the operator. Keep unconfirmed sections private."),
        ("retention", "Confirm the deletion trigger, retention exceptions and backup expiry. Test a synthetic expired record."),
        ("transfers", "Check the actual provider entity, subprocessors, storage and remote access countries. Verify any transfer safeguard."),
        ("recipients", "Trace browser and server requests to the contracted recipients. Confirm roles against current provider terms."),
        (".access", "Map read, export and deletion rights by role. Test permitted and denied cases on disposable fixtures."),
        (".purpose", "Identify the feature trigger and document why the data is used. Split materially different purposes."),
        (".basis", "Map the specific purpose to a verified legal ground and evidence of its conditions."),
        ("incomplete text", "Replace missing details in the approved content source. Retest visible copy in every language and reject a placeholder fixture."),
        ("web status", "Identify the response cause in routing or required configuration. Verify the public page returns 200 with complete content."),
        ("wrong path", "Check the actual destination after navigation, including locale parameters, redirects and login walls."),
        ("wrong heading", "Check the main heading against the intended page and rule out a home-page fallback."),
        ("locale", "Open each supported language independently. Verify the final route, language and complete translated sections."),
        ("copy_parity", "Compare each translated claim and control with the same approved ledger and record the differences."),
        ("notice not tested", "Link the decision to an actual tested web or native notice for every required language."),
        ("privacy disclosure", "Map this purpose to the tested privacy notice and verify that the section describes the processing."),
        ("privacy flows", "Inventory each processing purpose, including requests, logs, backups and server-side transfers."),
        ("orphaned surface", "Reconcile the tested surface with the applicable decision and link its evidence."),
        ("test not passed", "Reproduce the failed check, repair the cause and rerun it in the affected build. State any unavailable access."),
        ("evidence", "Attach a redacted reference to the actual observation, setting or test for this release."),
        ("sources", "Verify the current official provision and effective date, then link it by source ID. Leave inaccessible sources unverified."),
        ("review.law", "Verify applicable primary law, exceptions and current effective dates, and record the review."),
        ("decision", "Identify the feature and current legal trigger. Record applicability with evidence, or give the exact unresolved question."),
        ("surface", "Check each real page or control and its stable ID against the route and feature inventory."),
        ("flow", "Trace each processing path to a unique record and the matching tested disclosures."),
        ("runtime", "Test the actual feature and retain a redacted result for the specified environment."),
        ("coverage", "Compare the inventory against all routes, enabled features and access roles, and record omissions."),
        ("record.", "Identify the exact project and deployment boundary, documenting any genuine absence of routes or processing."),
    ):
        if token in error:
            return action
    return "Compare the private record with references/verification.md and rerun the affected check with actual evidence."


def report_errors(errors, stream):
    groups = {}
    for error in errors:
        groups.setdefault(remedy(error), []).append(error)
    for action, labels in groups.items():
        print("BLOCK", ", ".join(labels), file=stream)
        print("NEXT ", action, file=stream)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, nargs="?")
    parser.add_argument("--init", action="store_true", help="print a blank, blocked review record")
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    if args.init and args.record is None:
        print(json.dumps(start_record(args.revision), indent=2))
        return 0
    if args.init or args.record is None:
        parser.error("Choose either --init or a review file.")
    try:
        if not args.record.is_file() or args.record.stat().st_size > 16 * 1024 * 1024:
            raise ValueError("bad input")
        record = json.loads(args.record.read_text(encoding="utf-8"),
                            object_pairs_hook=reject_duplicates, parse_constant=invalid_number)
        errors = evaluate(record, args.revision)
    except (OSError, ValueError, RecursionError):
        print("Invalid JSON, duplicate keys, unreadable file or input over 16 MiB.", file=sys.stderr)
        print("NEXT  Check the file path, encoding and key uniqueness. Use redacted evidence references for large attachments.", file=sys.stderr)
        return 2
    report_errors(errors, sys.stderr)
    if errors:
        return 1
    print("Evidence structure consistent. Human and legal review remain separate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

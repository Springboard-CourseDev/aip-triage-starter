"""Command-line entry point: `triage <command>`.

Run `triage --help` for the list of commands. Most commands still work on
plain dicts from triage.store; `show` and `report` use the data classes
(TRI-9 tracks moving the rest).
"""

import argparse
import sys
from datetime import date

from triage import __version__, doctor, duplicates, export, report, rules, store
from triage.models import Issue, Labels
from triage.severity import parse_severity, to_priority


def _priority(value):
    # list and label show the old P scale; data files can hold either
    return to_priority(parse_severity(value))


def _get_issue(issue_id):
    issue = store.find(issue_id)
    if issue is None:
        print(f"No issue with id {issue_id}.", file=sys.stderr)
    return issue


def cmd_list(args):
    if args.which == "all":
        issues = store.load_all()
    else:
        issues = store.load(args.which)
    for issue in issues:
        labels = issue.get("labels") or rules.label(issue)
        print(
            f"#{issue['id']:<5} {issue['state']:<7} {labels['type']:<16} "
            f"{_priority(labels['severity']):<3} {labels['component']:<9} {issue['title']}"
        )
    return 0


def cmd_show(args):
    raw = _get_issue(args.id)
    if raw is None:
        return 1
    issue = Issue.from_dict(raw)
    print(f"#{issue.id}  {issue.title}")
    print(f"State:    {issue.state}")
    print(f"Author:   {issue.author}")
    print(f"Created:  {issue.created.isoformat()}")
    if issue.closed:
        print(f"Closed:   {issue.closed.isoformat()}")
    if issue.labels:
        sev = issue.labels.severity
        print(f"Labels:   {issue.labels.type}, {sev} ({to_priority(sev)}), {issue.labels.component}")
    if issue.resolution:
        print(f"Resolution: {issue.resolution}")
    print()
    print(issue.body)
    return 0


def cmd_label(args):
    issue = _get_issue(args.id)
    if issue is None:
        return 1
    result = rules.label(issue)
    print(f"#{issue['id']}  {issue['title']}")
    print(f"Type:      {result['type']}")
    print(f"Severity:  {result['severity']} ({parse_severity(result['severity'])})")
    print(f"Component: {result['component']}")
    print(f"Matched:   {', '.join(result['matched']) or '(no keywords, used defaults)'}")
    if issue["state"] == "closed" and issue.get("labels"):
        final = issue["labels"]
        print(f"Final labels: {final['type']}, {_priority(final['severity'])}, {final['component']}")
    if args.apply:
        if issue["state"] != "open":
            print("Only open issues can be labeled with --apply.", file=sys.stderr)
            return 1
        open_issues = store.load("open")
        for item in open_issues:
            if item["id"] == issue["id"]:
                item["labels"] = {k: result[k] for k in ("type", "severity", "component")}
        store.save_open(open_issues)
        print("Saved to data/open_issues.json.")
    return 0


def cmd_duplicates(args):
    issue = _get_issue(args.id)
    if issue is None:
        return 1
    # recently closed issues are left out on purpose, see docs/data.md
    candidates = store.load("archive") + store.load("open")
    found = duplicates.find_duplicates(issue, candidates)
    if not found:
        print(f"No likely duplicates found for #{issue['id']}.")
        return 0
    print(f"Likely duplicates of #{issue['id']} {issue['title']}:")
    for other, score in found:
        print(f"  #{other['id']:<5} {score:.2f}  {other['state']:<7} {other['title']}")
    return 0


def cmd_report(args):
    raw = store.load("open")
    issues = [Issue.from_dict(i) for i in raw]
    labels = {}
    for i in raw:
        found = i.get("labels") or rules.label(i)
        labels[i["id"]] = Labels.from_dict(found)
    print(report.format_report(report.build_report(issues, labels), date.today()))
    return 0


def cmd_export(args):
    issues = store.load("open")
    if args.output:
        with open(args.output, "w", newline="", encoding="utf-8") as f:
            export.write_csv(issues, f)
        print(f"Wrote {len(issues)} issues to {args.output}.")
    else:
        export.write_csv(issues, sys.stdout)
    return 0


def cmd_doctor(args):
    checks = doctor.run_checks()
    print(doctor.format_checks(checks))
    return 0 if doctor.all_required_ok(checks) else 1


def build_parser():
    parser = argparse.ArgumentParser(prog="triage", description="Triage Pinejot issue reports.")
    parser.add_argument("--version", action="version", version=f"triage {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("list", help="list issues with their labels")
    p.add_argument(
        "which",
        nargs="?",
        default="open",
        choices=["open", "recent", "archive", "all"],
        help="which issues to list (default: open)",
    )
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("show", help="show one issue")
    p.add_argument("id", type=int)
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("label", help="label one issue with the keyword rules")
    p.add_argument("id", type=int)
    p.add_argument("--apply", action="store_true", help="save the labels to an open issue")
    p.set_defaults(func=cmd_label)

    p = sub.add_parser("duplicates", help="find likely duplicates of one issue")
    p.add_argument("id", type=int)
    p.set_defaults(func=cmd_duplicates)

    p = sub.add_parser("report", help="summary of open issues")
    p.set_defaults(func=cmd_report)

    p = sub.add_parser("export", help="export open issues as CSV")
    p.add_argument("-o", "--output", help="file to write (default: print to the terminal)")
    p.set_defaults(func=cmd_export)

    p = sub.add_parser("doctor", help="check that setup worked")
    p.set_defaults(func=cmd_doctor)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

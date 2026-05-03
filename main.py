import argparse
import json
from parser import parse_file
from analyzer import analyze, detect_findings
from reporter import build_report
from ai_enricher import enrich_with_ai

def save_or_print(report, output):
    if output:
        with open(output, "w") as f:
            json.dump(report, f, indent=2)
        print(f"Report saved to {output}")
    else:
        print(json.dumps(report, indent=2))

def interactive_mode(events, stats):
    print("Interactive mode. Commands: stats, db, services, exit")
    while True:
        cmd = input("> ").strip()
        if cmd == "exit":
            break
        elif cmd == "stats":
            print(stats)
        elif cmd == "db":
            print(stats["db"])
        elif cmd == "services":
            for svc, data in stats["services"].items():
                print(svc, data)
        else:
            print("Unknown command")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True)
    parser.add_argument("--mode", choices=["basic", "ai"], default="basic")
    parser.add_argument("--interactive", action="store_true")
    parser.add_argument("--output", help="Save report to file")

    args = parser.parse_args()

    events = parse_file(args.file)
    stats = analyze(events)
    findings = detect_findings(stats)

    report = build_report(findings)

    if args.mode == "ai":
        print("Enriching report with AI..")
        enriched = enrich_with_ai(report)
        save_or_print(enriched, args.output)
    else:
        save_or_print(report, args.output)

    if args.interactive:
        interactive_mode(events, stats)

if __name__ == "__main__":
    main()

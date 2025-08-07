# app/app.py

import argparse
import os
import sys
import json 

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from scanners import secrets_scanner
from scanners import config_linter

def fetch_findings(scan_path):
    secret_results = secrets_scanner.scan_for_patterns(scan_path)
    config_results = config_linter.scan_for_patterns(scan_path)
    results = secret_results + config_results 
    for item in results:
        print(f"{item['file']}:{item['line_number']} — {item['type']} => {item['match']}")
    if args.json:
        with open("reports/secrets_report.json", "w") as f:
            json.dump(results, f, indent=2)
        print("[+] Saved JSON report to reports/secrets_report.json")

    if args.markdown:
        with open("reports/secrets_report.md", "w") as f:
            f.write("# 🔐 Secrets + Config Risk Report\n\n")
            for item in results:
                f.write(f"- **{item['type']}** in `{item['file']}` at line {item['line_number']}\n")
                f.write(f"  - Match: `{item['match']}`\n\n")
        print("[+] Saved Markdown report to reports/secrets_report.md")
    
    return results

parser = argparse.ArgumentParser(description="KeySifter - Scan code for secrets and config risks")

parser.add_argument("--path", type=str, required=True, help="Path to directory or file to scan")
parser.add_argument("--verbose", action="store_true", help="Enable verbose mode")
parser.add_argument("--json", action="store_true", help="Save results to JSON file")
parser.add_argument("--markdown", action="store_true", help="Save results to Markdown report")
parser.add_argument("--remediate", action="store_true", help="Use LLM to explain and suggest fixes")

args = parser.parse_args()

print(f"[+] Scanning path: {args.path}")
results = fetch_findings(args.path)

if args.verbose:
    print("[~] Verbose mode is ON")

if args.remediate:
    from agents import remediation_agent

    print("\n[🧠] Running LLM remediation for findings...")

    remediations = []

    for item in results:
        print(f"\n📍 Explaining: {item['type']} in {item['file']} (line {item['line_number']})")
        try:
            explanation = remediation_agent.explain_secret(item)
            print(explanation)
            remediations.append({
                "finding": item,
                "explanation": explanation
            })
        except Exception as e:
            print(f"❌ Failed to get remediation for {item['file']} line {item['line_number']}: {e}")

    os.makedirs("reports", exist_ok=True)
    with open("reports/remediations.md", "w") as f:
        f.write("# 🧠 KeySifter Remediation Report\n\n")
        for r in remediations:
            finding = r["finding"]
            explanation = r["explanation"]
            f.write(f"## 🔐 {finding['type']} — `{finding['file']}` line {finding['line_number']}\n")
            f.write(f"**Matched:** `{finding['match']}`\n\n")
            f.write(f"{explanation}\n\n---\n\n")

    print("Saved LLM remediation report to reports/remediations.md")

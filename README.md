-----KeySifter-----
Background scanner + AI Remediation Tool

Description: Tool scanning source code for secrets, API keys, misconfigs and employs an LLM agent to explain, suggest fixes, optionally generate reports.

FEATURES:
- Scans for hardcoded secrets (AWS keys, JWTs, API tokens)
- Lints config files (YAML, JSON, Dockerfile, .env) for security risks
- Uses GPT-4 to explain each issue and suggest how to fix it
- Saves reports in JSON or Markdown
-  Modular, testable, and ready for CI integration

Folder Structure: KeySifter/
├── agents/
│   └── remediation_agent.py       # LLM-based remediation logic
├── app/
│   └── app.py                     # Main CLI app script
├── cli/
│   └── keysifter_cli.py           # (Optional: consolidated CLI)
├── reports/
│   ├── example_report.md          # Sample Markdown report
│   └── remediations.md            # LLM-generated advice
├── scanners/
│   ├── config_linter.py           # Config risk scanner
│   └── secrets_scanner.py         # Secret regex-based scanner
├── test_repos/
│   └── sample_vulnerable_project/ # Sample vulnerable test files
│       ├── .env
│       ├── config.json
│       ├── config.yml
│       ├── Dockerfile
│       └── main.py
├── tests/
│   └── test_regexes.py            # Unit tests for patterns
├── .env                           # Your OpenAI key (not committed)
├── .gitignore
├── README.md
└── requirements.txt


Using the app:
- Installing 
--- pip install -r requirements.txt

- Running the scanner
--- python app/app.py --path test_repos/sample_vulnerable_project --json --markdown --remediate

Flag Definitions:

--path - add path to scan folder/file
--json - save findings to json format, located reports/secrets_report.json
--markdown - save findings to reports/secrets_reports.md
--remediate - GPT explains + suggests fix
--verbose - show more output during scan

Example Outputs:
//>> sample_vulnerable_project/.env:1 — Hardcoded Password => SECRET_KEY=plaintext123
//>> sample_vulnerable_project/Dockerfile:2 — Exposed Docker Port => EXPOSE 80

Markdown:
## 🔐 Hardcoded Password — `.env` line 1
## Matched: `SECRET_KEY=plaintext123`
## Anomaly Explanation
## ...

## Likely Threat
## ...

## Recommended Action
## ...


LLM Integration:
KeySifter uses OpenAI's GPT (via remediation_agent.py) to generate human-readable remediation advice.

To use it:
1. Add your API key to .env file
    OPENAI_API_KEY=sk-xxxxxxxx
2. Run with --remediate

Requirements:
- Python 3.8+
- openai, dotenv, argparse

Author: Ferro Gadhia - University of Surrey - Computer Science
https://www.linkedin.com/in/ferro-gadhia/
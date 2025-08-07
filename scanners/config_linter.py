import os
import re
import sys


patterns = {
    "Hardcoded Password": r"(password|passwd)[\s:=\"']{1,10}[a-zA-Z0-9@#\-_]{4,}",
    "Default Username": r"\b(username|user):?\s*(root|admin)\b",
    "Insecure HTTP URL": r"http://[^\s'\"]+",
    "Exposed Docker Port": r"EXPOSE\s+(80|443|22)",
    "Sensitive ENV Variable": r"(SECRET|TOKEN|KEY|PWD)[\s:=]+[a-zA-Z0-9\-_]{6,}",
}

config_extensions = (".env", ".yml", ".yaml", ".json", "Dockerfile")
ignore_dirs = {".git", "venv", "node_modules", "__pycache__"}


def match_line(line, line_number, filepath):

    results = []

    for name, pattern in patterns.items():
        matches = re.findall(pattern, line)
        for match in matches:
            results.append({
                "type": name,
                "match": match,
                "file": filepath,
                "line_number": line_number + 1 
            })

    return results

def scan_for_patterns(scan_path):

    pattern_outputs = []

    for root, dirs, files in os.walk(scan_path):
        dirs[:] = [d for d in dirs if d not in ignore_dirs]
        for file in files:
            if not os.path.splitext(file)[1] in config_extensions:
                continue
            filepath = os.path.join(root, file)

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    lines = f.readlines()
            except Exception as e:
                print(f"[!] Skipped file: {filepath} — {e}")
                continue

            for i, line in enumerate(lines):
                try:
                    matches = match_line(line, i, filepath)
                    pattern_outputs.extend(matches)
                except Exception as e:
                    print(f"[!] Error processing {filepath}, line {i+1}: {e}")

    return pattern_outputs

if __name__ == "__main__":
    scan_path = sys.argv[1] if len(sys.argv) > 1 else "."
    results = scan_for_patterns(scan_path)

    for item in results:
        print(f"{item['file']}:{item['line_number']} — {item['type']} => {item['match']}")

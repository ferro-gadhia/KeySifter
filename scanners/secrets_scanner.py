import os
import re

patterns = {
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "JWT": r"eyJ[a-zA-Z0-9-_]+\.[a-zA-Z0-9-_]+\.[a-zA-Z0-9-_]+",
    "Generic API Key": r"(?i)(api|secret|token|key)[\s:=\"']{1,10}[a-z0-9\-]{16,45}",
    "Slack Token": r"xox[baprs]-[0-9a-zA-Z]{10,48}",
}

ignore_dirs = {"venv", ".git", "node_modules", "__pycache__"}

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
    scan_path = "test_repos/sample_vulnerable_project"
    results = scan_for_patterns(scan_path)

    for item in results:
        print(f"{item['file']}:{item['line_number']} — {item['type']} => {item['match']}")

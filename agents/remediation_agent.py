import os
from openai import OpenAI
from dotenv import load_dotenv

from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")


print("SEARCHING: OPENAI_API_KEY =", os.getenv("OPENAI_API_KEY"))

if os.getenv("OPENAI_API_KEY") is None:
    raise RuntimeError("❌ Environment variable OPENAI_API_KEY not found!")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_secret(result: dict) -> str:
    prompt = f"""
                You are analyzing a potential security risk detected in a source codebase.

                ## 📄 Detection Details:
                - Type: {result['type']}
                - File: {result['file']}
                - Line: {result['line_number']}
                - Matched Value: {result['match']}

                ## 🎯 Your Task:
                Provide a concise, security-focused analysis in **Markdown format** with these sections:

                ---

                ### 🔍 Anomaly Explanation
                Explain why this match is a potential secret or security risk. Be brief but specific (e.g., "This string matches the pattern of an AWS access key which can grant cloud resource access").

                ### 🚨 Likely Threat
                What could happen if this secret was exposed in a public repo or exploited? Reference realistic exploit paths or attacker behavior.

                ### ✅ Recommended Action
                Give 2–3 precise steps a developer should take to fix this. Example: "Revoke the key, rotate credentials, and remove from version control history".

                ---

                **Do not include definitions, introductions, or generic advice. Focus on actionable insights.**
                """


    response = client.chat.completions.create(
        model="gpt-4-turbo",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a senior SOC analyst helping developers triage security issues from code scans. "
                    "Be clear, focused, and brief. Format all responses in Markdown using the following headers:\n\n"
                    "🔍 Anomaly Explanation\n🚨 Likely Threat\n✅ Recommended Action\n\n"
                    "Don't explain what a secret is. Don't speculate wildly. Just describe the risk and how to fix it. "
                    "Keep your language sharp and practical, as if you're writing a ticket or incident note for an engineering team."
                )

            },
            {"role": "user", "content": prompt},
        ]
    )

    return response.choices[0].message.content
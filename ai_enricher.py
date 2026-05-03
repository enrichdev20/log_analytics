import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"


def build_prompt(report: str) -> str:
    return f"""
You are a senior Site Reliability Engineer (SRE).

Analyze the following structured report/logs:
{report}

Your task is to produce a structured incident analysis.

STRICT RULES:
- Do NOT hallucinate facts not present in the input
- Every claim must be supported by evidence from the report
- Clearly distinguish symptoms vs root causes
- If unsure — explicitly state uncertainty
- Prefer conservative conclusions
- Group related findings together instead of listing per-service duplicates
- Avoid using "all" if specific services are known
- Explain causal relationships between findings where possible

OUTPUT FORMAT (JSON ONLY):

{{
  "incident_summary": "short explanation of what likely happened",

  "key_findings": [
    {{
      "what_happened": "...",
      "affected_services": ["..."],
      "severity": "low | medium | high | critical",
      "evidence": ["log line or fact from input"]
    }}
  ],

  "probable_causes": {{
    "primary": "...",
    "alternatives": ["..."]
  }},

  "impact": {{
    "affected_services": ["..."],
    "propagation": "how the issue spread"
  }},

  "uncertainty": [
    "what cannot be determined from logs alone"
  ],

  "next_steps": [
    "what to check next in infrastructure"
  ]
}}

IMPORTANT:
- Output MUST start with '{{' and end with '}}'
- Do NOT include any text before or after JSON
- Your response will be parsed by a strict JSON parser
- Any extra text will cause failure

Before returning the result:
- ensure it is valid JSON
- ensure no extra text exists
"""


def call_model(prompt: str) -> str:
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "llama3",
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.15
            }
        }
    )

    return response.json().get("response", "").strip()


def extract_json(text: str):
    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1 and end > start:
        return text[start:end + 1]

    return None


def enrich_with_ai(report: str):
    prompt = build_prompt(report)

    raw_output = call_model(prompt)

    json_str = extract_json(raw_output)

    if not json_str:
        return {
            "error": "No JSON found in model output",
            "raw_output": raw_output
        }

    try:
        return json.loads(json_str)
    except json.JSONDecodeError as e:
        return {
            "error": "JSON parsing failed",
            "exception": str(e),
            "extracted_json": json_str,
            "raw_output": raw_output
        }
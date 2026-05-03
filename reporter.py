def build_report(findings):
    if not findings:
        summary = "No clear incident detected."
        cause = ["No incident detected"]
        impact = ["No service degradation observed"]
    else:
        summary = "Performance degradation detected across services."
        cause = ["Likely database or downstream latency increase"]
        impact = ["Increased response times across request chain"]

    return {
        "incident_summary": summary,
        "key_findings": findings,
        "probable_cause": cause,
        "impact": impact,
        "uncertainty": [
            "No infrastructure metrics",
            "No historical baseline"
        ],
        "next_steps": [
            "Check DB slow queries",
            "Inspect connection pool",
            "Analyze slow endpoints",
            "Check downstream dependencies"
        ]
    }
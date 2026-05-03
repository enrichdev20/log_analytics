from collections import defaultdict


def analyze(events):
    stats = {
        "errors": 0,
        "services": defaultdict(lambda: {"latencies": []}),
        "db_latency": [],
        "requests": defaultdict(list)
    }

    for e in events:
        level = e.get("level")
        svc = e.get("service")
        metrics = e.get("metrics", {})
        req_id = e.get("request_id")

        if level == "ERROR":
            stats["errors"] += 1

        # latency
        if "latency_ms" in metrics:
            try:
                val = float(metrics["latency_ms"])
                stats["services"][svc]["latencies"].append(val)
            except:
                pass

        # DB latency
        if "db_latency_ms" in metrics:
            try:
                stats["db_latency"].append(float(metrics["db_latency_ms"]))
            except:
                pass

        # request tracking
        if req_id:
            stats["requests"][req_id].append({
                "service": svc,
                "latency": float(metrics.get("latency_ms", 0))
            })

    return stats


def detect_findings(stats):
    findings = []

    # 1. DB latency growth
    if stats["db_latency"]:
        if max(stats["db_latency"]) > min(stats["db_latency"]) * 1.5:
            findings.append({
                "title": "Increasing database latency",
                "severity": "medium",
                "evidence": [
                    f"db_latency range: from {min(stats['db_latency'])} to {max(stats['db_latency'])}"
                ]
            })

    # 2. Request chain degradation
    slow_chains = 0
    for req_id, chain in stats["requests"].items():
        total = sum(x["latency"] for x in chain)
        if total > 800:  # threshold
            slow_chains += 1

    if slow_chains > 0:
        findings.append({
            "title": "Slow end-to-end request chains",
            "severity": "medium",
            "evidence": [f"{slow_chains} slow requests detected"]
        })

    # 3. Service imbalance (one service slower)
    for svc, data in stats["services"].items():
        if data["latencies"]:
            avg = sum(data["latencies"]) / len(data["latencies"])
            if avg > 200:
                findings.append({
                    "title": f"High latency in {svc}",
                    "severity": "medium",
                    "evidence": [f"avg latency: {avg} ms"]
                })

    # 4. Silent degradation
    if stats["errors"] == 0 and findings:
        findings.append({
            "title": "Silent degradation (no errors but performance issues)",
            "severity": "high",
            "evidence": ["No ERROR logs but latency anomalies detected"]
        })

    return findings
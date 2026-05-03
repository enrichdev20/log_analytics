import json
import re

KV_PATTERN = re.compile(r'(\w+)=([^\s]+)')

def parse_line(line: str):
    line = line.strip()
    if not line:
        return None

    if line.startswith("{"):
        try:
            data = json.loads(line)
            return {
                "timestamp": data.get("ts"),
                "service": data.get("service"),
                "level": data.get("level"),
                "request_id": data.get("request_id"),
                "metrics": data,
                "raw": line
            }
        except Exception:
            return None

    parts = line.split(" ", 3)
    if len(parts) < 4:
        return None

    ts, level, service, rest = parts
    metrics = dict(KV_PATTERN.findall(rest))

    return {
        "timestamp": ts,
        "service": service,
        "level": level,
        "request_id": metrics.get("request_id"),
        "metrics": metrics,
        "raw": line
    }

def parse_file(path):
    events = []
    with open(path) as f:
        for line in f:
            e = parse_line(line)
            if e:
                events.append(e)
    return events

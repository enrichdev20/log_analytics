# Log Analyzer (SRE Task)

## Overview

This project analyzes production-style logs and produces a structured explanation of system behavior, including:

- what happened
- why it likely happened
- database-related signals
- impact and uncertainty

The solution is designed to reflect how an engineer approaches real production incidents using incomplete and noisy data.

---

## Features

- Mixed log parsing (plain text and JSON)
- Signal extraction (latency, errors, database metrics)
- Pattern detection (contention, stability, anomalies)
- Structured incident report generation
- Optional AI-enhanced reasoning via Ollama
- Interactive exploration mode

---

## Project Structure

main.py            CLI entrypoint  
parser.py          log parsing  
analyzer.py        signal extraction and detection  
reporter.py        structured report generation  
ai_enricher.py     AI integration (Ollama)  

---

## Installation

Clone the repository:

git clone <your-repo-url>  
cd log-analyzer  

---

## Virtual Environment Setup (Recommended)

Create and activate a virtual environment to isolate dependencies.

### macOS / Linux

python3 -m venv venv  
source venv/bin/activate  

### Windows (PowerShell)

python -m venv venv  
venv\Scripts\Activate.ps1  

### Install dependencies

pip install --upgrade pip  
pip install -r requirements.txt  

### Deactivate when done

deactivate  

---

## Usage

### Basic Mode (Pure Python)

python main.py --file it_task_log.log  

---

### AI Mode (Ollama)

Make sure Ollama is running locally:

ollama run llama3  

Then run:

python main.py --file it_task_log.log --mode ai  

---

### Interactive Mode

python main.py --file it_task_log.log --interactive  

Available commands:

stats       show aggregated stats  
db          show database metrics  
services    show per-service latency  
exit        quit interactive mode  

---

### Save Output

python main.py --file it_task_log.log --output report.json  

---

## Example Output

{
  "incident_summary": "No clear incident detected...",
  "key_findings": [
    {
      "title": "No DB contention",
      "severity": "low",
      "evidence": ["waiting_clients always 0"]
    }
  ]
}

---

## Approach

The solution follows a structured SRE workflow:

1. Parse logs into structured events  
2. Extract signals (latency, errors, database metrics)  
3. Detect patterns (contention, instability, anomalies)  
4. Distinguish cause vs downstream effects  
5. Generate conclusions supported by evidence  

---

## AI Usage

AI is used as an optional enhancement layer, not as the primary analysis engine.

Tool used:
- Ollama (local LLM, for example llama3)

Where AI is used:
- Refining incident summary  
- Improving clarity of probable cause  

What worked well:
- Improved explanation quality  
- Better phrasing of uncertainty  
- Clearer summaries of structured findings  

What did not work well:
- Direct log analysis via AI produced unreliable results  
- AI tends to hallucinate issues when given raw logs  

Final approach:
- Core analysis is fully deterministic (Python)  
- AI is applied only to structured data  

---

## Limitations

- No historical baseline for comparison  
- Limited time window of logs  
- Cannot detect issues outside of logs (infrastructure, network, etc.)  

---

## Author Notes

This solution demonstrates:

- structured incident analysis  
- signal-to-noise judgment  
- database-aware reasoning  
- pragmatic use of AI in engineering workflows  

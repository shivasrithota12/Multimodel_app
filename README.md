# Multi-Model Comparison Tool

Send one question to four LLMs via OpenRouter and compare their answers,
latency, and cost side by side in the terminal.

## Setup

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS / Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your OpenRouter key to .env
#    (copy .env.example or create the file manually)
echo OPENROUTER_API_KEY=sk-or-... > .env
```

## Run

```bash
python main.py
```

## What you see

For each of the four models the tool prints:
- a short preview of the answer
- latency in seconds
- input + output token counts
- estimated cost in USD

## Secrets

Your API key lives only in `.env`, which is listed in `.gitignore` and
is never committed to the repository.

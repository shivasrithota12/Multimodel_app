# Spec — Multi-Model Comparison Tool

## Goal
Ask one question to four LLMs via OpenRouter and show each answer
with its speed and cost, so I can compare models for a real task.

## Input
- A single question (string). Hardcoded first; later read from input().

## Output (per model)
- answer text
- latency (seconds)
- tokens (input / output)
- cost (USD)

## Models (OpenRouter IDs)
- openai/gpt-4o-mini
- anthropic/claude-haiku-4-5
- google/gemini-2.0-flash-001
- qwen/qwen-2.5-7b-instruct

## Pipeline
1. Load OPENROUTER_API_KEY from .env via python-dotenv.
2. Create one OpenAI client pointed at https://openrouter.ai/api/v1.
3. For each model: send the question, time the call, read token usage.
4. cost = in_tokens * in_price_per_M / 1_000_000 + out_tokens * out_price_per_M / 1_000_000
5. Print all four results side by side in a readable terminal table.

## Error handling
- Wrap each model call in try/except; on failure log the error and continue.
- Set a per-call timeout of 30 seconds.

## Done when
- One run shows four answers, each labelled with model name, latency, and cost.
- One failing model (e.g. wrong model ID) does not stop the others.
- No API key appears anywhere in the source code.

import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

# Models to compare and their prices per million tokens (input, output)
MODELS = [
    "openai/gpt-4o-mini",
    "anthropic/claude-haiku-4-5",
    "google/gemini-2.0-flash-001",
    "qwen/qwen-2.5-7b-instruct",
]

PRICES = {
    "openai/gpt-4o-mini":           (0.15,  0.60),
    "anthropic/claude-haiku-4-5":   (0.80,  4.00),
    "google/gemini-2.0-flash-001":  (0.10,  0.40),
    "qwen/qwen-2.5-7b-instruct":    (0.07,  0.14),
}


def ask(question: str, model: str) -> dict:
    """Send question to one model; return answer, latency, tokens, and cost."""
    in_price, out_price = PRICES.get(model, (0, 0))

    start = time.time()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": question}],
        timeout=30,
    )
    latency = time.time() - start

    answer = response.choices[0].message.content or ""
    in_tok = response.usage.prompt_tokens
    out_tok = response.usage.completion_tokens
    cost = (in_tok * in_price + out_tok * out_price) / 1_000_000

    return {
        "model": model,
        "answer": answer,
        "latency": latency,
        "in_tokens": in_tok,
        "out_tokens": out_tok,
        "cost": cost,
    }


def print_results(results: list[dict]) -> None:
    """Print a side-by-side comparison table in the terminal."""
    col = 36          # column width for each model
    sep = "-" * col

    # Header row
    print("\n" + "=" * (col * len(results)))
    for r in results:
        label = r["model"].split("/")[-1][:col - 2]
        print(f"  {label:<{col - 2}}", end="")
    print()
    print((sep + "  ") * len(results))

    # Answer preview (up to 3 lines of ~col chars each)
    max_lines = 6
    previews = []
    for r in results:
        text = r.get("answer") or r.get("error", "")
        words = text.split()
        lines, current = [], []
        for word in words:
            if len(" ".join(current + [word])) > col - 2:
                lines.append(" ".join(current))
                current = [word]
            else:
                current.append(word)
        if current:
            lines.append(" ".join(current))
        previews.append(lines[:max_lines])

    for i in range(max_lines):
        for p in previews:
            cell = p[i] if i < len(p) else ""
            print(f"  {cell:<{col - 2}}", end="")
        print()

    print((sep + "  ") * len(results))

    # Metrics row
    for r in results:
        if "error" in r:
            print(f"  {'ERROR':<{col - 2}}", end="")
        else:
            meta = (
                f"{r['latency']:.1f}s  "
                f"{r['in_tokens']}+{r['out_tokens']}tok  "
                f"${r['cost']:.5f}"
            )
            print(f"  {meta:<{col - 2}}", end="")
    print()
    print("=" * (col * len(results)) + "\n")


def main():
    question = "In one short paragraph, what is the most important skill for a software engineer to develop, and why?"

    print(f"\nQuestion: {question}\n")
    print("Querying models ...\n")

    results = []
    for model in MODELS:
        print(f"  → {model} ...", end=" ", flush=True)
        try:
            result = ask(question, model)
            print(f"done ({result['latency']:.1f}s)")
        except Exception as exc:
            print(f"FAILED: {exc}")
            result = {"model": model, "error": str(exc)}
        results.append(result)

    print_results(results)


if __name__ == "__main__":
    main()


import json
import statistics


def load_results(filename):
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


def calculate_metrics(results):
    return {
        "input_tokens": statistics.mean(
            r["input_tokens"] for r in results
        ),
        "output_tokens": statistics.mean(
            r["output_tokens"] for r in results
        ),
        "latency": statistics.mean(
            r["latency_s"] for r in results
        )
    }


baseline = load_results("results_baseline.json")
improved = load_results("results_improved.json")

b = calculate_metrics(baseline)
i = calculate_metrics(improved)

print("\n========== CHATBOT COMPARISON ==========")

print("\nBASELINE CHATBOT")
print("Average Input Tokens:", round(b["input_tokens"], 2))
print("Average Output Tokens:", round(b["output_tokens"], 2))
print("Average Response Time:", round(b["latency"], 2), "seconds")

print("\nIMPROVED CHATBOT")
print("Average Input Tokens:", round(i["input_tokens"], 2))
print("Average Output Tokens:", round(i["output_tokens"], 2))
print("Average Response Time:", round(i["latency"], 2), "seconds")

reduction = (
    (b["input_tokens"] - i["input_tokens"])
    / b["input_tokens"]
) * 100

print("\nInput Token Reduction:", round(reduction, 2), "%")
print("\n========================================")

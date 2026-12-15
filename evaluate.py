
import json

def load_results(filename):
    with open(filename, encoding="utf-8") as file:
        return json.load(file)


baseline = load_results("results_baseline.json")
improved = load_results("results_improved.json")

if len(baseline) != len(improved):
    raise ValueError(
        "Baseline and improved results must have the same number of questions."
    )

print("\n========== ANSWER QUALITY EVALUATION ==========")

print("""
EVALUATION RULE:
1 = Answer is factually correct, relevant, and sufficiently complete.
0 = Answer is incorrect, misleading, irrelevant, or misses essential information.

Evaluate both answers using the same rule.
""")

baseline_score = 0
improved_score = 0

baseline_wrong = []
improved_wrong = []

for i in range(len(baseline)):

    print(f"\n{'=' * 55}")
    print(f"Question {i + 1}: {baseline[i]['question']}")

    print("\nBaseline Answer:")
    print(baseline[i]["answer"])

    while True:
        try:
            b = int(input("\nWas baseline answer correct? (1/0): "))
            if b in (0, 1):
                break
            print("Please enter only 1 or 0.")
        except ValueError:
            print("Please enter only 1 or 0.")

    print("\nImproved Answer:")
    print(improved[i]["answer"])

    while True:
        try:
            imp = int(input("\nWas improved answer correct? (1/0): "))
            if imp in (0, 1):
                break
            print("Please enter only 1 or 0.")
        except ValueError:
            print("Please enter only 1 or 0.")

    baseline_score += b
    improved_score += imp

    if b == 0:
        baseline_wrong.append(i + 1)

    if imp == 0:
        improved_wrong.append(i + 1)


total = len(baseline)

if total == 0:
    raise ValueError("No questions available for evaluation.")

baseline_accuracy = round((baseline_score / total) * 100, 2)
improved_accuracy = round((improved_score / total) * 100, 2)

print("\n========== FINAL QUALITY RESULTS ==========")

print(f"Total Questions: {total}")
print(f"Baseline Correct: {baseline_score}/{total}")
print(f"Baseline Accuracy: {baseline_accuracy}%")

print(f"\nImproved Correct: {improved_score}/{total}")
print(f"Improved Accuracy: {improved_accuracy}%")

print("\nBaseline Incorrect Questions:", baseline_wrong)
print("Improved Incorrect Questions:", improved_wrong)

print("\nAccuracy Improvement:",
      round(improved_accuracy - baseline_accuracy, 2),
      "percentage points")

print("===========================================")

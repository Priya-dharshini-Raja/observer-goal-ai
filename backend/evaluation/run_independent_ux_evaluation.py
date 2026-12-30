import json
import sys
from pathlib import Path

# Add backend directory to Python import path
BACKEND_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BACKEND_DIR))

from ux_agent import ux_analysis_agent, UX_CATEGORIES

from ux_agent import ux_analysis_agent, UX_CATEGORIES
import json
from pathlib import Path
from collections import defaultdict

from ux_agent import ux_analysis_agent, UX_CATEGORIES


# ==================================================
# 1. FILE PATHS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "independent_ux_queries.json"

RESULT_PATH = BASE_DIR / "independent_ux_results.json"


# ==================================================
# 2. LOAD DATASET
# ==================================================

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    test_data = json.load(file)

categories = list(UX_CATEGORIES.keys())

print("\n========== UX AGENT EVALUATION ==========")

print("Total test cases:", len(test_data))
print("Total UX categories:", len(categories))


# ==================================================
# 3. INITIALIZE METRICS
# ==================================================

metrics = {
    category: {
        "TP": 0,
        "FP": 0,
        "FN": 0,
        "TN": 0
    }
    for category in categories
}

results = []

exact_matches = 0

total_correct_labels = 0
total_predicted_labels = 0
total_expected_labels = 0

total_true_positives = 0
total_false_positives = 0
total_false_negatives = 0


# ==================================================
# 4. EVALUATE EACH QUERY
# ==================================================

for index, item in enumerate(test_data, start=1):

    query = item["query"]

    expected = set(item["expected_categories"])

    # Validate expected category labels.
    unknown_categories = expected - set(categories)

    if unknown_categories:
        raise ValueError(
            f"Unknown expected categories in test case {index}: "
            f"{unknown_categories}"
        )

    # Run UX agent.
    response = ux_analysis_agent(query)

    predicted = {
        area
        for finding in response["findings"]
        for area in finding["ux_area"]
    }

    # Validate predicted categories.
    unknown_predictions = predicted - set(categories)

    if unknown_predictions:
        raise ValueError(
            f"Unknown predicted categories in test case {index}: "
            f"{unknown_predictions}"
        )

    # Exact match.
    is_correct = predicted == expected

    if is_correct:
        exact_matches += 1

    # Calculate category-level metrics.
    for category in categories:

        expected_positive = category in expected
        predicted_positive = category in predicted

        if expected_positive and predicted_positive:
            metrics[category]["TP"] += 1

        elif not expected_positive and predicted_positive:
            metrics[category]["FP"] += 1

        elif expected_positive and not predicted_positive:
            metrics[category]["FN"] += 1

        else:
            metrics[category]["TN"] += 1

    # Overall multilabel counts.
    true_positives = len(expected & predicted)
    false_positives = len(predicted - expected)
    false_negatives = len(expected - predicted)

    total_true_positives += true_positives
    total_false_positives += false_positives
    total_false_negatives += false_negatives

    total_correct_labels += len(expected & predicted)
    total_predicted_labels += len(predicted)
    total_expected_labels += len(expected)

    result = {
        "test_case": index,
        "query": query,
        "expected_categories": sorted(expected),
        "predicted_categories": sorted(predicted),
        "correct": is_correct,
        "true_positives": true_positives,
        "false_positives": false_positives,
        "false_negatives": false_negatives
    }

    results.append(result)

    print(f"\nTest {index}: {query}")
    print("Expected:", sorted(expected))
    print("Predicted:", sorted(predicted))
    print("Result:", "CORRECT" if is_correct else "INCORRECT")


# ==================================================
# 5. CALCULATE CATEGORY METRICS
# ==================================================

category_results = {}

precision_values = []
recall_values = []
f1_values = []

for category in categories:

    tp = metrics[category]["TP"]
    fp = metrics[category]["FP"]
    fn = metrics[category]["FN"]
    tn = metrics[category]["TN"]

    precision = tp / (tp + fp) if (tp + fp) else 0.0

    recall = tp / (tp + fn) if (tp + fn) else 0.0

    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall)
        else 0.0
    )

    category_results[category] = {
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1_score": round(f1, 4),
        "TP": tp,
        "FP": fp,
        "FN": fn,
        "TN": tn,
        "support": tp + fn
    }

    precision_values.append(precision)
    recall_values.append(recall)
    f1_values.append(f1)


# ==================================================
# 6. MACRO AND MICRO METRICS
# ==================================================

macro_precision = (
    sum(precision_values) / len(precision_values)
    if precision_values else 0.0
)

macro_recall = (
    sum(recall_values) / len(recall_values)
    if recall_values else 0.0
)

macro_f1 = (
    sum(f1_values) / len(f1_values)
    if f1_values else 0.0
)

micro_precision = (
    total_true_positives /
    (total_true_positives + total_false_positives)
    if (total_true_positives + total_false_positives)
    else 0.0
)

micro_recall = (
    total_true_positives /
    (total_true_positives + total_false_negatives)
    if (total_true_positives + total_false_negatives)
    else 0.0
)

micro_f1 = (
    2 * micro_precision * micro_recall /
    (micro_precision + micro_recall)
    if (micro_precision + micro_recall)
    else 0.0
)

exact_match_accuracy = (
    exact_matches / len(test_data)
    if test_data else 0.0
)

# Multilabel accuracy: correctly predicted labels divided by
# all expected and predicted positive labels.
label_accuracy = (
    total_correct_labels /
    (
        total_correct_labels
        + total_false_positives
        + total_false_negatives
    )
    if (
        total_correct_labels
        + total_false_positives
        + total_false_negatives
    )
    else 0.0
)


# ==================================================
# 7. DISPLAY CATEGORY REPORT
# ==================================================

print("\n========== CATEGORY METRICS ==========")

print(
    f"{'Category':<28}"
    f"{'Precision':<12}"
    f"{'Recall':<12}"
    f"{'F1-score':<12}"
    f"{'Support':<10}"
)

for category, data in category_results.items():

    print(
        f"{category:<28}"
        f"{data['precision']:<12.2%}"
        f"{data['recall']:<12.2%}"
        f"{data['f1_score']:<12.2%}"
        f"{data['support']:<10}"
    )


# ==================================================
# 8. DISPLAY OVERALL SUMMARY
# ==================================================

print("\n========== OVERALL SUMMARY ==========")

print("Total queries:", len(test_data))
print("Exact matches:", exact_matches)

print(
    "Exact-match accuracy:",
    f"{exact_match_accuracy:.2%}"
)

print(
    "Label accuracy:",
    f"{label_accuracy:.2%}"
)

print(
    "Macro precision:",
    f"{macro_precision:.2%}"
)

print(
    "Macro recall:",
    f"{macro_recall:.2%}"
)

print(
    "Macro F1-score:",
    f"{macro_f1:.2%}"
)

print(
    "Micro precision:",
    f"{micro_precision:.2%}"
)

print(
    "Micro recall:",
    f"{micro_recall:.2%}"
)

print(
    "Micro F1-score:",
    f"{micro_f1:.2%}"
)


# ==================================================
# 9. CONFUSION MATRIX (ONE-VS-REST)
# ==================================================

print("\n========== CONFUSION MATRIX ==========")

for category in categories:

    data = metrics[category]

    print(f"\n{category}")

    print("                 Predicted")
    print("                 Positive   Negative")

    print(
        f"Actual Positive  "
        f"{data['TP']:<10}"
        f"{data['FN']}"
    )

    print(
        f"Actual Negative  "
        f"{data['FP']:<10}"
        f"{data['TN']}"
    )


# ==================================================
# 10. INCORRECT PREDICTIONS
# ==================================================

incorrect_results = [
    result
    for result in results
    if not result["correct"]
]

print("\n========== INCORRECT PREDICTIONS ==========")

if incorrect_results:

    for result in incorrect_results:

        print("\nQuery:", result["query"])
        print("Expected:", result["expected_categories"])
        print("Predicted:", result["predicted_categories"])

else:

    print("No incorrect predictions.")


# ==================================================
# 11. SAVE EVALUATION RESULTS
# ==================================================

evaluation_summary = {

    "evaluation_type": "UX Agent Multi-label Classification",

    "total_queries": len(test_data),

    "exact_matches": exact_matches,

    "exact_match_accuracy": round(
        exact_match_accuracy, 4
    ),

    "label_accuracy": round(
        label_accuracy, 4
    ),

    "macro_precision": round(
        macro_precision, 4
    ),

    "macro_recall": round(
        macro_recall, 4
    ),

    "macro_f1_score": round(
        macro_f1, 4
    ),

    "micro_precision": round(
        micro_precision, 4
    ),

    "micro_recall": round(
        micro_recall, 4
    ),

    "micro_f1_score": round(
        micro_f1, 4
    ),

    "category_metrics": category_results,

    "incorrect_predictions": incorrect_results,

    "all_results": results
}


with open(RESULT_PATH, "w", encoding="utf-8") as file:

    json.dump(
        evaluation_summary,
        file,
        indent=4,
        ensure_ascii=False
    )


# ==================================================
# 12. COMPLETION
# ==================================================

print("\n========================================")

print("UX EVALUATION COMPLETED")

print("Results saved to:")
print(RESULT_PATH)

print("========================================")

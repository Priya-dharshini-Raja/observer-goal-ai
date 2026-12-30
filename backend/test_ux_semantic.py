
from sentence_transformers import SentenceTransformer, util


# ==================================================
# 1. LOAD SEMANTIC MODEL
# ==================================================

print("\nLoading semantic model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Semantic model loaded successfully.")


# ==================================================
# 2. UX CATEGORY DESCRIPTIONS
# ==================================================

UX_CATEGORY_DESCRIPTIONS = {

    "usability": (
        "Difficulty completing tasks, complicated workflows, "
        "unnecessary steps, too many clicks, confusing interactions, "
        "and problems using application features."
    ),

    "accessibility": (
        "Digital accessibility barriers affecting people with disabilities, "
        "including screen reader compatibility, keyboard-only operation, "
        "missing alternative text, inaccessible controls, and insufficient "
        "colour contrast."
    ),

    "navigation": (
        "Difficulty finding specific pages, locating account settings, "
        "searching for information, finding order history, understanding "
        "menus, and moving between pages on a website."
    ),

    "interface_design": (
        "Visual user interface problems involving inconsistent layouts, "
        "poor visual arrangement, overlapping elements, inconsistent "
        "design components, and confusing visual presentation."
    ),

    "responsiveness": (
        "Web pages and application layouts fail to adapt to mobile phones, "
        "tablets, desktops, or different screen dimensions. Elements "
        "overflow, become cut off, or display incorrectly on small screens."
    ),

    "readability": (
        "Written text is difficult to read because of tiny font sizes, "
        "poor typography, insufficient line spacing, unclear wording, "
        "and low text readability."
    ),

    "feedback_and_loading": (
        "Application response and system feedback problems, including "
        "slow page loading, missing loading indicators, unclear error "
        "messages, and no confirmation after completing an action."
    ),

    "transaction_experience": (
        "Payment and financial transaction problems, including failed "
        "payments, pending transfers, delayed transactions, missing "
        "transaction records, and incorrect payment status."
    ),

    "account_access_experience": (
        "Account authentication and session problems, including unexpected "
        "logout, forced session termination, login failures, inability "
        "to sign in, and unexpected account access restrictions."
    ),

    "notification_experience": (
        "Problems with application alerts and notifications, including "
        "delayed notifications, missing notifications, notifications "
        "that never arrive, late alerts, and unclear notification messages."
    ),

}


# ==================================================
# 3. CATEGORY-SPECIFIC THRESHOLDS
# ==================================================

UX_THRESHOLDS = {

    "usability": 0.37,

    "accessibility": 0.50,

    "navigation": 0.40,

    "interface_design": 0.50,

    "responsiveness": 0.50,

    "readability": 0.50,

    "feedback_and_loading": 0.40,

    "transaction_experience": 0.40,

    "account_access_experience": 0.40,

    "notification_experience": 0.38,

}


# ==================================================
# 4. ENCODE CATEGORY DESCRIPTIONS
# ==================================================

category_names = list(UX_CATEGORY_DESCRIPTIONS.keys())

category_descriptions = [
    UX_CATEGORY_DESCRIPTIONS[name]
    for name in category_names
]

print("\nEncoding UX category descriptions...")

category_embeddings = model.encode(
    category_descriptions,
    convert_to_tensor=True,
    normalize_embeddings=True
)

print("Category descriptions encoded successfully.")


# ==================================================
# 5. SEMANTIC CATEGORY DETECTION
# ==================================================

def detect_ux_categories(text, margin=0.08):

    text_embedding = model.encode(
        text,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    similarities = util.cos_sim(
        text_embedding,
        category_embeddings
    )[0]

    results = []

    for index, score in enumerate(similarities):

        category = category_names[index]

        similarity_score = float(score)

        threshold = UX_THRESHOLDS[category]

        results.append({

            "category": category,

            "similarity": round(
                similarity_score, 4
            ),

            "threshold": threshold,

            "detected": similarity_score >= threshold

        })

    # Sort categories by similarity score
    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    # Get highest similarity score
    highest_score = results[0]["similarity"]

    # Apply confidence-margin experiment
    for result in results:

        if result["detected"]:

            score_difference = (
                highest_score - result["similarity"]
            )

            result["score_difference"] = round(
                score_difference, 4
            )

            result["final_detected"] = (
                score_difference <= margin
            )

        else:

            result["score_difference"] = None

            result["final_detected"] = False

    return results


# ==================================================
# 6. TEST QUERIES
# ==================================================

test_queries = [

    "The application logs me out even while I am actively using it.",

    "People who use assistive reading software cannot understand the buttons.",

    "The website becomes unusable when opened on a mobile phone.",

    "Customers struggle to locate their order history.",

    "The payment remains pending for a long time.",

    "The text is too tiny to read comfortably.",

    "The application does not show whether my request was successful.",

    "The notification arrives several hours after the event.",

    "The checkout process requires too many unnecessary steps.",

    "The visual arrangement of elements is inconsistent across pages."

]


# ==================================================
# 7. RUN EVALUATION
# ==================================================

print("\n========================================")
print("    UX SEMANTIC DETECTION EVALUATION")
print("========================================")

print("\nCategory-specific thresholds:")

for category, threshold in UX_THRESHOLDS.items():

    print(f"{category}: {threshold}")

print("\nConfidence margin: 0.08")


for query in test_queries:

    print("\n----------------------------------------")

    print("Query:", query)

    print("----------------------------------------")

    predictions = detect_ux_categories(query)

    # Display all category similarity scores
    for prediction in predictions:

        print(
            f"{prediction['category']}: "
            f"Score={prediction['similarity']} | "
            f"Threshold={prediction['threshold']} | "
            f"Detected={prediction['detected']} | "
            f"Final={prediction['final_detected']} | "
            f"Difference={prediction['score_difference']}"
        )

    # Extract final detected categories
    detected_categories = [

        prediction["category"]

        for prediction in predictions

        if prediction["final_detected"]

    ]

    print("\nFinal detected categories:")

    if detected_categories:

        for category in detected_categories:

            print("-", category)

    else:

        print("No category detected")


# ==================================================
# 8. EVALUATION COMPLETED
# ==================================================

print("\n========================================")

print("         EVALUATION COMPLETED")

print("========================================")

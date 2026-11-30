
from goal_model import detect_goals

test_cases = [
    {
        "name": "Exclude Security",
        "query": "Evaluate the technical architecture and API performance. Do not perform a security audit.",
        "excluded": "security"
    },
    {
        "name": "Exclude Technical",
        "query": "Perform a security audit and identify vulnerabilities. Do not evaluate technical performance.",
        "excluded": "technical"
    },
    {
        "name": "Exclude Business",
        "query": "Evaluate website usability and navigation. Business analysis is outside the scope.",
        "excluded": "business"
    },
    {
        "name": "Exclude UX",
        "query": "Analyze the company's revenue and profitability. Do not evaluate user experience.",
        "excluded": "user_experience"
    }
]

for test in test_cases:
    print("\n" + "=" * 65)
    print("TEST:", test["name"])
    print("QUERY:", test["query"])

    result = detect_goals(test["query"])

    print("PRIMARY GOAL:", result["primary_goal"])
    print("SELECTED GOALS:", result["goal_weights"])

    excluded = test["excluded"]

    if excluded not in result["goal_weights"]:
        print("RESULT: PASS")
    else:
        print("RESULT: FAIL - Excluded goal was selected")

from goal_model import detect_goals

test_cases = {
    "Security Researcher": (
        "I am a security researcher. Analyze the website for "
        "security vulnerabilities, authentication weaknesses, "
        "data protection risks, and possible attacks."
    ),

    "Technical Architect": (
        "I am a technical architect. Evaluate the system architecture, "
        "code quality, API performance, scalability, and technical "
        "infrastructure."
    ),

    "Business Manager": (
        "I am a business manager. Analyze business opportunities, "
        "revenue generation, customer acquisition, profitability, "
        "and market growth."
    ),

    "Normal Website User": (
        "I am a normal website user. Evaluate the website's ease of use, "
        "navigation, accessibility, interface design, and user experience."
    ),

    "Security + Technical": (
        "I want to analyze security vulnerabilities and evaluate "
        "technical scalability, system architecture, and API performance."
    ),

    "General Overview": (
        "Give me a general overview of this website, including its "
        "important features and overall functioning."
    )
}

for scenario, query in test_cases.items():
    print("\n" + "=" * 75)
    print("SCENARIO:", scenario)
    print("QUERY:", query)

    try:
        result = detect_goals(query)

        print("\nPrimary Goal:")
        print(result.get("primary_goal"))

        print("\nSelected Goal Weights:")
        print(result.get("goal_weights"))

        print("\nKeyword Scores:")
        print(result.get("keyword_scores"))

        print("\nSemantic Scores:")
        print(result.get("semantic_scores"))

        print("\nHybrid Scores:")
        print(result.get("hybrid_scores"))

        print("\nDetection Method:")
        print(result.get("method"))

    except Exception as error:
        print("ERROR:", error)

print("\n" + "=" * 75)
print("DIAGNOSTIC TEST COMPLETED")

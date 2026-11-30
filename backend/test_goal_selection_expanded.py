from goal_model import detect_goals

test_cases = {
    "Test 1 - Banking Security": (
        "Analyze the banking website for security vulnerabilities, "
        "authentication weaknesses, fraud risks and data protection."
    ),

    "Test 2 - Healthcare Technical": (
        "Evaluate the healthcare application architecture, API performance, "
        "system scalability and database efficiency."
    ),

    "Test 3 - E-commerce Business": (
        "Analyze the e-commerce platform's revenue, profitability, "
        "customer acquisition and business growth opportunities."
    ),

    "Test 4 - Food Delivery UX": (
        "Evaluate the food delivery application's navigation, usability, "
        "accessibility, interface design and customer experience."
    ),

    "Test 5 - Security and Technical": (
        "Identify banking security vulnerabilities and evaluate "
        "system architecture, scalability and API performance."
    ),

    "Test 6 - Business and UX": (
        "Evaluate e-commerce revenue opportunities and improve "
        "customer experience, usability and shopping navigation."
    ),

    "Test 7 - Healthcare Security and Technical": (
        "Analyze patient data security risks and evaluate healthcare "
        "system architecture, API reliability and technical scalability."
    ),

    "Test 8 - General Overview": (
        "Provide a general overview of the website and explain "
        "its important features and overall functioning."
    ),

    "Test 9 - Security Only with Technical Context": (
        "Perform a security audit of the website. Identify vulnerabilities, "
        "authentication risks and data breaches. Do not evaluate performance."
    ),

    "Test 10 - Technical Only with Security Context": (
        "Evaluate the website's technical architecture, code quality, "
        "API response performance and scalability. Focus only on "
        "technical engineering."
    ),

    "Test 11 - Business Only with Technical Context": (
        "Analyze the company's revenue model, customer acquisition, "
        "profitability and market opportunities. Focus on business growth."
    ),

    "Test 12 - UX Only with Business Context": (
        "Evaluate the website's navigation, interface design, accessibility "
        "and ease of use from an ordinary customer's perspective."
    )
}

for name, query in test_cases.items():
    print("\n" + "=" * 75)
    print(name)
    print("Query:", query)

    try:
        result = detect_goals(query)

        print("Primary Goal:", result.get("primary_goal"))
        print("Selected Goals:", result.get("goal_weights"))
        print("Keyword Scores:", result.get("keyword_scores"))
        print("Semantic Scores:", result.get("semantic_scores"))
        print("Hybrid Scores:", result.get("hybrid_scores"))

    except Exception as error:
        print("ERROR:", error)

print("\nEXPANDED DIAGNOSTIC TEST COMPLETED")

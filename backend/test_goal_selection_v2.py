from goal_model import detect_goals

tests = {
    "Security only": (
        "Analyze security vulnerabilities, authentication risks "
        "and database protection."
    ),

    "Security with technical context": (
        "Analyze security vulnerabilities, including API security "
        "and database protection. Do not evaluate technical performance."
    ),

    "Technical only": (
        "Evaluate system architecture, code quality, API performance "
        "and scalability."
    ),
    

    "Technical with security context": (
        "Evaluate technical architecture and API performance. "
        "Security analysis is outside the scope."
    ),

    "Security and Technical": (
        "Perform a security audit and separately evaluate "
        "technical scalability and system architecture."
    ),

    "Business only": (
        "Analyze revenue, profitability, customer acquisition "
        "and business growth."
    ),

    "Business and UX": (
        "Evaluate business revenue opportunities and separately "
        "analyze customer experience and website usability."
    ),

    "UX only": (
        "Evaluate navigation, accessibility, interface design "
        "and ease of use."
    ),

    "General overview": (
        "Give me a general overview of this website and its features."
    )
}

for name, query in tests.items():
    result = detect_goals(query)
    print("\n", "=" * 60)
    print(name)
    print("Primary:", result["primary_goal"])
    print("Selected:", result["goal_weights"])

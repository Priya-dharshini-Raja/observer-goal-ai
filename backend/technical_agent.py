
import re


# ==================================================
# 1. TECHNICAL KEYWORD CATEGORIES
# ==================================================

TECHNICAL_CATEGORIES = {

    "architecture": {
        "keywords": [
            "architecture",
            "system design",
            "microservices",
            "monolithic",
            "backend",
            "frontend",
            "distributed system"
        ],
        "review_question": (
            "Is the system architecture appropriate for "
            "the application's requirements?"
        ),
        "recommended_check": (
            "Review component responsibilities, dependencies, "
            "service boundaries, and architectural design."
        )
    },

    "api": {
        "keywords": [
            "api",
            "rest api",
            "endpoint",
            "http",
            "api request",
            "api response",
            "error handling",
            "input validation"
        ],
        "review_question": (
            "Are the APIs designed and implemented appropriately?"
        ),
        "recommended_check": (
            "Review API documentation, input validation, "
            "error handling, and response consistency."
        )
    },

    "database": {
        "keywords": [
            "database",
            "sql",
            "mongodb",
            "mysql",
            "postgresql",
            "query",
            "queries",
            "data storage",
            "indexing",
            "repeated database queries"
        ],
        "review_question": (
            "Is the database design and query processing suitable?"
        ),
        "recommended_check": (
            "Review database schema, indexing, query efficiency, "
            "caching, and data consistency."
        )
    },

    "integration": {
        "keywords": [
            "integration",
            "third-party",
            "external service",
            "payment gateway",
            "api integration"
        ],
        "review_question": (
            "Are the integrated services communicating reliably?"
        ),
        "recommended_check": (
            "Review service communication, error handling, "
            "timeouts, and integration dependencies."
        )
    },

    "infrastructure": {
        "keywords": [
            "server",
            "cloud",
            "hosting",
            "infrastructure",
            "deployment",
            "server configuration"
        ],
        "review_question": (
            "Is the infrastructure configured appropriately?"
        ),
        "recommended_check": (
            "Review server configuration, deployment setup, "
            "resource usage, and availability."
        )
    },

    "scalability": {
        "keywords": [
            "scalability",
            "scalable",
            "load balancing",
            "concurrent users",
            "high traffic",
            "increasing workload"
        ],
        "review_question": (
            "Can the system handle increasing workloads?"
        ),
        "recommended_check": (
            "Review load-testing results, resource limits, "
            "concurrency handling, and scaling strategies."
        )
    },

    "performance": {
        "keywords": [
            "performance",
            "response time",
            "latency",
            "optimization",
            "slow",
            "throughput",
            "without caching",
            "no caching",
            "inefficient queries"
        ],
        "review_question": (
            "Does the application meet its performance requirements?"
        ),
        "recommended_check": (
            "Measure response times, database query efficiency, "
            "resource consumption, and application bottlenecks."
        )
    },

    "technology": {
        "keywords": [
            "technology",
            "framework",
            "programming language",
            "software",
            "python",
            "fastapi",
            "java",
            "javascript",
            "react",
            "node.js"
        ],
        "review_question": (
            "Are the selected technologies suitable for the project?"
        ),
        "recommended_check": (
            "Review technology compatibility, maintainability, "
            "security support, and project requirements."
        )
    }
}


# ==================================================
# 2. DEFAULT TECHNICAL PRIORITY
# ==================================================

TECHNICAL_PRIORITY = {

    "architecture": "informational",
    "api": "informational",
    "database": "informational",
    "integration": "informational",
    "infrastructure": "informational",
    "scalability": "informational",
    "performance": "informational",
    "technology": "informational"

}


# ==================================================
# 3. SENTENCE PROCESSING
# ==================================================

def split_sentences(content: str) -> list:

    sentences = re.split(r'(?<=[.!?])\s+', content)

    return [
        sentence.strip()
        for sentence in sentences
        if sentence.strip()
    ]


# ==================================================
# 4. DETECT POTENTIAL TECHNICAL WEAKNESSES
# ==================================================

def detect_technical_weakness(sentence: str) -> bool:

    weakness_patterns = [
        r"\bvery high\b",
        r"\bhigh response time\b",
        r"\bhigh response times\b",
        r"\bslow api response\b",
        r"\bslow api responses\b",
        r"\bpoor performance\b",
        r"\bperformance degradation\b",
        r"\bresponse time is high\b",

        r"\bwithout\b",
        r"\bno\b",
        r"\bnot\b",
        r"\bslow\b",
        r"\bpoor\b",
        r"\bproblems?\b",
        r"\bincrease(?:s|d)?\b",
        r"\binconsistent\b",
        r"\binefficient\b",
        r"\bfailed\b",
        r"\bfails\b",
        r"\bcannot\b",
        r"\bunable\b",
        r"\bdoes not\b",
        r"\bdoesn't\b",
        r"\bmissing\b",
        r"\bexcessive\b",
        r"\brepeated\b",
        r"\boverloaded\b",
        r"\bunavailable\b",
        r"\bunstable\b",
        r"\bhigh latency\b",
        r"\blong response time\b"

    ]

    sentence_lower = sentence.lower()

    return any(
        re.search(pattern, sentence_lower)
        for pattern in weakness_patterns
    )


# ==================================================
# 5. CLASSIFY TECHNICAL PRIORITY
# ==================================================

def classify_technical_priority(
    sentence: str,
    matched_categories: list
) -> str:

    sentence_lower = sentence.lower()

    is_weakness = detect_technical_weakness(sentence)

    if not is_weakness:

        return "informational"

    # High priority indicators
    high_priority_patterns = [
        r"\bapi response times? (?:are|is) very high\b",
        r"\bresponse times? (?:are|is) very high\b",
        r"\bvery high response times?\b",
        r"\bextremely high response times?\b",
        r"\bslow response times under high traffic\b",
        r"\bcannot handle\b",
        r"\bunable to handle\b",
        r"\bapplication crashes\b",
        r"\bsystem crashes\b",
        r"\bservice unavailable\b",
        r"\bsevere performance\b",
        r"\bcritical failure\b",
        r"\bcomplete failure\b",
        r"\bvery high latency\b"

    ]

    if any(
        re.search(pattern, sentence_lower)
        for pattern in high_priority_patterns
    ):

        return "high"

    # Medium priority indicators
    medium_priority_patterns = [

        r"\bslow response\b",
        r"\bconsistency problems?\b",
        r"\bresponse times? increase(?:s|d)?\b",

        r"\bwithout caching\b",
        r"\bno caching\b",
        r"\brepeated database queries\b",
        r"\bslow response times\b",
        r"\binconsistent error handling\b",
        r"\binefficient queries\b",
        r"\bpoor performance\b",
        r"\bhigh latency\b",
        r"\bexcessive resource usage\b"

    ]

    if any(
        re.search(pattern, sentence_lower)
        for pattern in medium_priority_patterns
    ):

        return "medium"

    # Category-based fallback for potential weaknesses
    if "scalability" in matched_categories:

        return "high"

    if (
        "performance" in matched_categories
        or "database" in matched_categories
        or "api" in matched_categories
    ):

        return "medium"

    if "infrastructure" in matched_categories:

        return "medium"

    return "low"


# ==================================================
# 6. GENERATE COMBINED REVIEW QUESTION
# ==================================================

def generate_review_question(matched_categories: list) -> str:

    if len(matched_categories) == 1:

        return TECHNICAL_CATEGORIES[
            matched_categories[0]
        ]["review_question"]

    return (
        "Are the identified technical components working "
        "together efficiently and meeting system requirements?"
    )


# ==================================================
# 7. GENERATE COMBINED RECOMMENDATION
# ==================================================

def generate_recommended_check(matched_categories: list) -> str:

    recommendations = []

    for category in matched_categories:

        recommendation = TECHNICAL_CATEGORIES[
            category
        ]["recommended_check"]

        if recommendation not in recommendations:

            recommendations.append(recommendation)

    return " ".join(recommendations)


# ==================================================
# 8. TECHNICAL ANALYSIS AGENT
# ==================================================

def technical_analysis_agent(content: str) -> dict:

    if not isinstance(content, str) or not content.strip():

        return {
            "agent": "technical_analysis",
            "total_findings": 0,
            "findings": [],
            "note": "No valid technical content was provided."
        }

    findings = []

    sentences = split_sentences(content)

    for sentence in sentences:

        sentence_lower = sentence.lower()

        matched_categories = []

        matched_keywords = []

        # Identify matching technical categories
        for category, details in TECHNICAL_CATEGORIES.items():

            category_matches = [
                keyword
                for keyword in details["keywords"]
                if re.search(
                    r"\b" + re.escape(keyword) + r"\b",
                    sentence_lower
                )
            ]

            if category_matches:

                matched_categories.append(category)

                matched_keywords.extend(category_matches)

        # Generate structured findings
        if matched_categories:

            priority = classify_technical_priority(
                sentence,
                matched_categories
            )

            findings.append({

                "observation": sentence,

                "technical_area": matched_categories,

                "matched_keywords": matched_keywords,

                "priority": priority,

                "review_question": generate_review_question(
                    matched_categories
                ),

                "recommended_check": generate_recommended_check(
                    matched_categories
                ),

                "status": "requires_review"

            })

    return {

        "agent": "technical_analysis",

        "total_findings": len(findings),

        "findings": findings,

        "note": (
            "The agent identifies technical information and "
            "generates preliminary review suggestions. "
            "These findings are not verified technical defects "
            "or confirmed performance issues. Priority levels "
            "are preliminary assessments based on detected "
            "language patterns and technical categories."
        )
    }

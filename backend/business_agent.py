
import re


# ==================================================
# 1. BUSINESS KEYWORD CATEGORIES
# ==================================================

BUSINESS_CATEGORIES = {

    "revenue": {
        "keywords": [
            "revenue",
            "income",
            "earnings",
            "revenue growth",
            "sales revenue",
            "recurring revenue",
            "monthly revenue",
            "annual revenue",
            "revenue decline",
            "revenue loss",
        ],
        "review_question": (
            "Is the business generating sufficient and sustainable revenue?"
        ),
        "recommended_check": (
            "Review revenue trends, income sources, recurring revenue, "
            "and revenue growth."
        ),
    },

    "profitability": {
        "keywords": [
            "profit",
            "profitability",
            "net profit",
            "gross profit",
            "operating profit",
            "profit margin",
            "loss",
            "losses",
            "operational costs",
            "operating costs",
            "increasing operational costs",
            "operational expenses",
            "operating expenses",
            "cost reduction",
            "cost optimization",
            "high expenses",
            "rising costs",
        ],
        "review_question": "Is the business operating profitably?",
        "recommended_check": (
            "Review profit margins, operating expenses, cost structure, "
            "operational costs, and overall financial performance."
        ),
    },

    "market_analysis": {
        "keywords": [
            "market",
            "market share",
            "market demand",
            "target market",
            "market trends",
            "competitor",
            "competition",
            "customer segment",
        ],
        "review_question": (
            "Is the business positioned effectively in its target market?"
        ),
        "recommended_check": (
            "Review market demand, competitor activity, customer segments, "
            "and market opportunities."
        ),
    },

    "business_growth": {
        "keywords": [
            "checkout process frequently fails",
            "causing customers to abandon their carts",
            "checkout failure",
            "checkout failures",
            "checkout process fails",
            "failed checkout",
            "failed checkouts",
            "customers abandon their carts",
            "customer abandons their cart",
            "cart abandonment rate",
            "abandonment of carts",
            "growth",
            "business expansion",
            "scaling",
            "expansion",
            "customer acquisition",
            "customer retention",
            "business development",
            "customer satisfaction",
            "customer drop-offs",
            "customer churn",
            "customer loyalty",
            "repeat purchases",
            "customer lifetime value",
            "abandon shopping carts",
            "abandoned shopping carts",
            "shopping cart abandonment",
            "cart abandonment",
            "abandoned carts",
            "customer complaints",
            "customer complaint",
            "customer loss",
            "losing customers",
            "loss of customers",
            "customer dissatisfaction",
            "customer feedback",
            "customer experience",
            "customer retention rate",
            "customer acquisition cost",
        ],
        "review_question": (
            "Does the business have opportunities for sustainable growth?"
        ),
        "recommended_check": (
            "Review growth trends, customer acquisition, retention, "
            "customer complaints, expansion opportunities, and business strategy."
        ),
    },

    "business_model": {
        "keywords": [
            "business model",
            "subscription model",
            "revenue model",
            "value proposition",
            "business strategy",
            "operating model",
        ],
        "review_question": (
            "Is the business model suitable and sustainable?"
        ),
        "recommended_check": (
            "Review the value proposition, revenue model, operating model, "
            "and long-term business sustainability."
        ),
    },

    "pricing": {
        "keywords": [
            "pricing",
            "price",
            "discount",
            "pricing strategy",
            "product cost",
            "service cost",
        ],
        "review_question": (
            "Is the pricing strategy appropriate for the market and customers?"
        ),
        "recommended_check": (
            "Review pricing structure, customer willingness to pay, "
            "competitor pricing, and discount policies."
        ),
    },

    "sales": {
        "keywords": [
            "sales",
            "sales growth",
            "sales performance",
            "sales conversion",
            "conversion rate",
            "sales pipeline",
            "declining sales",
            "sales decline",
            "low conversion",
        ],
        "review_question": (
            "Is the business converting potential customers into sales effectively?"
        ),
        "recommended_check": (
            "Review sales trends, conversion rates, sales pipeline, "
            "and customer purchasing behavior."
        ),
    },

    "investment": {
        "keywords": [
            "investment",
            "investor",
            "funding",
            "capital",
            "return on investment",
            "roi",
            "financial resources",
        ],
        "review_question": (
            "Are investments and financial resources being used effectively?"
        ),
        "recommended_check": (
            "Review investment allocation, funding requirements, "
            "expected returns, and financial risks."
        ),
    },

    # NEW CATEGORY 1: CUSTOMER TRUST

    "customer_trust": {
        "keywords": [
            "customer trust",
            "customers trust",
            "trust loss",
            "losing trust",
            "loss of trust",
            "brand reputation",
            "reputation damage",
            "reputational damage",
            "data breach",
            "customer confidence",
            "brand image",
            "public trust",
        ],
        "review_question": (
            "Could the identified issue affect customer trust "
            "or the business reputation?"
        ),
        "recommended_check": (
            "Review customer confidence, data protection practices, "
            "reputation risks, customer communication, and trust recovery measures."
        ),
    },

    # NEW CATEGORY 2: OPERATIONAL RISK

    "operational_risk": {
        "keywords": [
            "checkout process frequently fails",
            "checkout failure",
            "checkout failures",
            "failed checkout",
            "failed checkouts",
            "checkout process fails",
            "operational risk",
            "service disruption",
            "service unavailable",
            "service unavailability",
            "system downtime",
            "downtime",
            "outage",
            "application unavailable",
            "website unavailable",
            "service interruption",
            "operational continuity",
            "business continuity",
            "peak business hours",
            "business disruption",
            "becomes unavailable",
            "frequently unavailable",
            "frequently becomes unavailable",
            "application unavailable",
            "service unavailability",
            "service unavailable",
            "delivery delay",
            "delivery delays",
            "delayed delivery",
            "delayed deliveries",
            "late delivery",
            "late deliveries",
            "shipping delay",
            "shipping delays",
            "order delay",
            "order delays",
            "delivery issues",
        ],
        "review_question": (
            "Could the identified issue disrupt normal business operations?"
        ),
        "recommended_check": (
            "Review service availability, downtime frequency, "
            "business continuity plans, recovery procedures, "
            "and operational impact."
        ),
    },

    # NEW CATEGORY 3: BUSINESS RISK

    "business_risk": {
        "keywords": [
            "business risk",
            "financial risk",
            "regulatory impact",
            "legal impact",
            "reputational risk",
            "compliance risk",
            "operational impact",
            "financial impact",
            "business impact",
            "security incident",
            "fraud risk",
        ],
        "review_question": (
            "What potential business risks could arise from the identified issue?"
        ),
        "recommended_check": (
            "Review financial exposure, regulatory obligations, "
            "reputational consequences, compliance requirements, "
            "and business risk mitigation."
        ),
    },
}


# ==================================================
# 2. BUSINESS PRIORITY MAPPING
# ==================================================

BUSINESS_PRIORITY = {

    "revenue": "high",
    "profitability": "high",
    "market_analysis": "low",
    "business_growth": "medium",
    "business_model": "medium",
    "pricing": "medium",
    "sales": "high",
    "investment": "medium",

    "customer_trust": "high",
    "operational_risk": "high",
    "business_risk": "high",

}


# ==================================================
# 3. SENTENCE AND OBSERVATION PROCESSING
# ==================================================


def split_sentences(content: str) -> list:
    """Split content into independent business observations."""

    sentences = re.split(
        r"(?<!Rs\.)(?<=[.!?])\s+",
        content,
        flags=re.IGNORECASE
    )

    verbs = (
        r"experienced|experiences|reported|reports|"
        r"shows|showed|has|have|had|is|are|was|were|"
        r"faces|faced|facing|increased|increases|increasing|"
        r"decreased|decreases|declined|declines|"
        r"lost|loses|losing|becomes|became|"
        r"remains|remain|continues|continued|"
        r"causes|caused|affects|affected|"
        r"reduces|reduced|disrupts|disrupted|"
        r"fails|failed|cannot|unable"
    )

    observations = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        clauses = re.split(
            rf",\s*(?:and\s+)?(?={verbs}\b)|"
            rf"\s+and\s+(?={verbs}\b)",
            sentence,
            flags=re.IGNORECASE
        )

        for clause in clauses:

            clause = clause.strip(" ,;")

            # Separate common coordinated business issues.
            issue_clauses = re.split(
                r"\s+and\s+(?="
                r"(?:revenue|sales|profit|profits|"
                r"operational costs|operating costs|"
                r"customer churn|customer complaints|"
                r"brand reputation|delivery delays|"
                r"website downtime|cart abandonment)"
                r"\b)",
                clause,
                flags=re.IGNORECASE
            )

            for issue in issue_clauses:

                issue = issue.strip(" ,;")

                if issue:
                    observations.append(issue)

    return observations

# ==================================================
# 4. FIND MATCHED BUSINESS CATEGORIES
# ==================================================

def detect_business_categories(sentence: str) -> tuple:

    sentence_lower = sentence.lower()

    matched_categories = []
    matched_keywords = []

    for category, details in BUSINESS_CATEGORIES.items():

        category_matches = [
            keyword
            for keyword in details["keywords"]
            if re.search(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                sentence_lower
            )
        ]

        if category_matches:

            matched_categories.append(category)

            matched_keywords.extend(category_matches)

    return matched_categories, matched_keywords


# ==================================================
# 5. GENERATE BUSINESS PRIORITY
# ==================================================

def classify_business_priority(matched_categories: list) -> str:

    priority_order = {
        "informational": 0,
        "low": 1,
        "medium": 2,
        "high": 3,
        "critical": 4,
    }

    priorities = [
        BUSINESS_PRIORITY.get(category, "low")
        for category in matched_categories
    ]

    return max(
        priorities,
        key=lambda value: priority_order.get(value, 0)
    )


# ==================================================
# 6. GENERATE REVIEW QUESTION
# ==================================================

def generate_business_review_question(
    matched_categories: list
) -> str:

    if len(matched_categories) == 1:

        return BUSINESS_CATEGORIES[
            matched_categories[0]
        ]["review_question"]

    return (
        "How do the identified business factors affect "
        "financial performance, customer relationships, "
        "and operational sustainability?"
    )


# ==================================================
# 7. GENERATE RECOMMENDATIONS
# ==================================================

def generate_business_recommendations(
    matched_categories: list
) -> str:

    recommendations = []

    for category in matched_categories:

        recommendation = BUSINESS_CATEGORIES[
            category
        ]["recommended_check"]

        if recommendation not in recommendations:

            recommendations.append(recommendation)

    return " ".join(recommendations)


# ==================================================
# 8. BUSINESS ANALYSIS AGENT
# ==================================================

def business_analysis_agent(content: str) -> dict:
    """Identify business information and generate review suggestions."""

    if not isinstance(content, str) or not content.strip():

        return {
            "agent": "business_analysis",
            "total_findings": 0,
            "findings": [],
            "note": "No valid business content was provided."
        }

    findings = []

    for sentence in split_sentences(content):

        matched_categories, matched_keywords = (
            detect_business_categories(sentence)
        )

        if not matched_categories:
            continue

        priority = classify_business_priority(
            matched_categories
        )

        findings.append({

            "observation": sentence,

            "business_area": matched_categories,

            "matched_keywords": matched_keywords,

            "priority": priority,

            "review_question": generate_business_review_question(
                matched_categories
            ),

            "recommended_check": generate_business_recommendations(
                matched_categories
            ),

            "status": "requires_review",

        })

    return {

        "agent": "business_analysis",

        "total_findings": len(findings),

        "findings": findings,

        "note": (
            "The agent identifies business-related information and "
            "generates preliminary review suggestions. These findings "
            "are not verified business conclusions or financial assessments. "
            "Priority levels are preliminary category-based assessments "
            "and require human review."
        ),

    }

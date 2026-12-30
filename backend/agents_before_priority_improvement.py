
import re


# ==================================================
# 1. SECURITY KEYWORD CATEGORIES
# ==================================================

SECURITY_CATEGORIES = {

    "authentication": {
        "keywords": [
            "authentication",
            "login",
            "log in",
            "sign in",
            "multi-factor authentication",
            "two-factor authentication",
            "mfa",
            "otp",
            "login attempts",
            "brute force",
            "brute-force",
            "rate limiting",
            "login rate limiting",
        ],
        "review_question": "Are users' identities verified securely?",
        "recommended_check": (
            "Review login mechanisms, password policies, "
            "multi-factor authentication, and session management."
        ),
    },

    "authorization": {
        "keywords": [
            "authorization",
            "permission",
            "role-based access",
            "privilege",
            "access control",
            "unauthorized access",
            "broken access control",
        ],
        "review_question": (
            "Are users restricted to the resources they are allowed to access?"
        ),
        "recommended_check": (
            "Review user roles, permissions, access restrictions, "
            "and privilege escalation protections."
        ),
    },

    "data_protection": {
        "keywords": [
            "encryption",
            "encrypted",
            "without encryption",
            "unencrypted",
            "not encrypted",
            "plaintext",
            "plain text",
            "data protection",
            "data security",
            "sensitive data",
            "personal information",
            "data breach",
        ],
        "review_question": (
            "Is sensitive information adequately protected?"
        ),
        "recommended_check": (
            "Review encryption at rest and in transit, "
            "data storage practices, and sensitive-data handling."
        ),
    },

    "password_security": {
        "keywords": [
            "password",
            "password hashing",
            "weak password",
            "password policy",
            "password storage",
            "passwords without encryption",
            "passwords stored without encryption",
            "plaintext password",
            "plain text password",
            "passwords stored in plaintext",
        ],
        "review_question": (
            "Are passwords stored and managed securely?"
        ),
        "recommended_check": (
            "Review password hashing, password policies, "
            "reset mechanisms, and protection against brute-force attacks."
        ),
    },

    "vulnerability": {
        "keywords": [
            "vulnerability",
            "vulnerabilities",
            "security flaw",
            "security weakness",
            "sql injection",
            "cross-site scripting",
            "xss",
            "csrf",
        ],
        "review_question": (
            "Does the application contain potential security weaknesses?"
        ),
        "recommended_check": (
            "Perform security testing, dependency checks, "
            "input validation reviews, and vulnerability assessments."
        ),
    },

    "privacy": {
        "keywords": [
            "privacy",
            "user data",
            "personal data",
            "data collection",
            "data sharing",
            "privacy policy",
        ],
        "review_question": (
            "Is user information collected and handled appropriately?"
        ),
        "recommended_check": (
            "Review data collection, consent, retention, "
            "sharing practices, and privacy controls."
        ),
    },

    "network_security": {
        "keywords": [
            "firewall",
            "network security",
            "https",
            "ssl",
            "tls",
            "secure connection",
            "network traffic",
        ],
        "review_question": (
            "Are network communications adequately protected?"
        ),
        "recommended_check": (
            "Review network configuration, secure protocols, "
            "firewall rules, and communication security."
        ),
    },
}


# ==================================================
# 2. SECURITY PRIORITY MAPPING
# ==================================================

SECURITY_PRIORITY = {

    "authentication": "medium",
    "authorization": "high",
    "data_protection": "high",
    "password_security": "high",
    "vulnerability": "high",
    "privacy": "medium",
    "network_security": "medium",

}


# ==================================================
# 3. SENTENCE PROCESSING
# =================================================
def split_sentences(content: str) -> list:
    """Split content into independent security observations."""

    sentences = re.split(r"(?<=[.!?])\s+", content)

    # Common verbs that indicate a new observation or action.
    verbs = (
        r"uses?|stores?|has|have|lacks?|does|do|"
        r"is|are|was|were|allows?|exposes?|transmits?|"
        r"sends?|collects?|shares?|protects?|encrypts?|"
        r"hashes?|implements?|supports?|requires?|"
        r"provides?|disables?|enables?|fails?|"
        r"cannot|can't|doesn't|don't"
    )

    observations = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        # Split coordinated actions, preserving their original order.
        clauses = re.split(
            rf",\s*(?:and\s+)?(?={verbs}\b)|"
            rf"\s+and\s+(?={verbs}\b)",
            sentence,
            flags=re.IGNORECASE
        )

        for clause in clauses:

            clause = clause.strip(" ,;")

            if clause:
                observations.append(clause)

    return observations



# ==================================================
# 4. FINDING CLASSIFICATION
# ==================================================

def classify_security_finding(sentence: str) -> dict:
    """
    Identify security categories and distinguish
    normal security mechanisms from potential weaknesses.
    """

    sentence_lower = sentence.lower()

    matched_categories = []
    matched_keywords = []

    for category, details in SECURITY_CATEGORIES.items():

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

    if not matched_categories:
        return None

    # --------------------------------------------------
    # Identify potential weakness indicators
    # --------------------------------------------------

    weakness_patterns = [
        r"\bwithout\b",
        r"\bno\b",
        r"\bnot\b",
        r"\bunencrypted\b",
        r"\bplaintext\b",
        r"\bplain text\b",
        r"\bweak\b",
        r"\binsecure\b",
        r"\bexposed\b",
        r"\bunauthorized\b",
        r"\bmissing\b",
        r"\bdisabled\b",
        r"\bimproper\b",
        r"\bdoes not\b",
        r"\bdo not\b",
        r"\bnever\b",
        r"\ballows\b",
        r"\bdoesn't\b",
    ]

    is_potential_weakness = any(
        re.search(pattern, sentence_lower)
        for pattern in weakness_patterns
    )

    # A normal authentication mechanism is not itself
    # a confirmed vulnerability.
    if (
        "authentication" in matched_categories
        and not is_potential_weakness
    ):
        return {
            "observation": sentence,
            "security_area": matched_categories,
            "matched_keywords": matched_keywords,
            "priority": "informational",
            "review_question": (
                "Does the authentication mechanism provide "
                "appropriate protection?"
            ),
            "recommended_check": (
                "Verify password hashing, login protection, "
                "multi-factor authentication and session management."
            ),
            "status": "requires_review",
        }
    # --------------------------------------------------
    # Determine priority
    # --------------------------------------------------
    priority = max(
        [
            SECURITY_PRIORITY.get(category, "medium")
            for category in matched_categories
        ],
        key=lambda value: {
            "informational": 0,
            "low": 1,
            "medium": 2,
            "high": 3,
            "critical": 4,
        }.get(value, 0)
    )

    # Lack of login rate limiting is a potential
    # authentication weakness, not automatically critical.

    if (
        "rate limiting" in sentence_lower
        and any(word in sentence_lower for word in ["no ", "without", "missing", "does not"])
    ):
        priority = "medium"

    primary_category = matched_categories[0]

    primary_details = SECURITY_CATEGORIES[primary_category]

    return {
        "observation": sentence,
        "security_area": matched_categories,
        "matched_keywords": matched_keywords,
        "priority": priority,
        "review_question": primary_details["review_question"],
        "recommended_check": primary_details["recommended_check"],
        "status": "requires_review",
    }


# ==================================================
# 5. SECURITY ANALYSIS AGENT
# ==================================================

def security_analysis_agent(content: str) -> dict:
    """
    Identify security-related information and generate
    preliminary review suggestions.
    """

    if not isinstance(content, str):
        raise TypeError("Content must be a string.")

    findings = []

    for sentence in split_sentences(content):

        finding = classify_security_finding(sentence)

        if finding:
            findings.append(finding)

    return {

        "agent": "security_analysis",

        "total_findings": len(findings),

        "findings": findings,

        "note": (
            "The agent identifies security-related information and "
            "generates preliminary review suggestions. These findings "
            "are not verified security vulnerabilities. Priority levels "
            "are preliminary assessments and require security review."
        ),

    }

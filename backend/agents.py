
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
            "one-time password",
            "login attempts",
            "brute force",
            "brute-force",
            "rate limiting",
            "login rate limiting",
            "authentication weakness",
            "authentication weaknesses",
            "weak authentication",
            "insecure authentication",
            "otp security",
            "otp vulnerability",
        ],
        "review_question": "Are users' identities verified securely?",
        "recommended_check": (
            "Review login mechanisms, password policies, "
            "multi-factor authentication, OTP validation, "
            "and protection against brute-force attacks."
        ),
    },

    "authorization": {
        "keywords": [
                "authorization",
                "permission",
                "permissions",
                "role-based access",
                "privilege",
                "privilege escalation",
                "access control",
                "unauthorized access",
                "unauthorized account access",
                "unauthorized account usage",
                "broken access control",
                "access control weakness",
                "access control vulnerability",
                "unauthorized users can access",
                "unauthorized user access",
                "unauthorized users",
                "confidential account data",
            ],
        "review_question": (
            "Are users restricted to the resources they are allowed to access?"
        ),
        "recommended_check": (
            "Review user roles, permissions, access restrictions, "
            "unauthorized account access, and privilege escalation protections."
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
            "sensitive data exposure",
            "sensitive information exposure",
            "personal information",
            "personal data exposure",
            "data breach",
            "data leakage",
            "data leak",
            "exposed customer data",
            "customer information exposure",
        ],
        "review_question": (
            "Is sensitive information adequately protected?"
        ),
        "recommended_check": (
            "Review encryption at rest and in transit, "
            "data storage practices, sensitive-data handling, "
            "and protection against information exposure."
        ),
    },

    "password_security": {
        "keywords": [
            "password",
            "password hashing",
            "weak password",
            "weak passwords",
            "password policy",
            "password storage",
            "passwords without encryption",
            "passwords stored without encryption",
            "passwords are stored without encryption",
            "plaintext password",
            "plain text password",
            "passwords stored in plaintext",
            "password vulnerability",
            "password vulnerabilities",
            "passwords without proper hashing",
            "passwords stored without proper hashing",
            "passwords are not hashed",
            "passwords not hashed",
            "proper hashing",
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
            "security flaws",
            "security weakness",
            "security weaknesses",
            "sql injection",
            "cross-site scripting",
            "xss",
            "csrf",
            "security vulnerability",
            "security vulnerabilities",
            "exploitable weakness",
            "exploitable vulnerability",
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
            "user consent",
            "data retention",
            "unauthorized data sharing",
            "customer privacy",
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
            "unencrypted communication",
            "insecure connection",
            "man-in-the-middle",
            "mitm",
        ],
        "review_question": (
            "Are network communications adequately protected?"
        ),
        "recommended_check": (
            "Review network configuration, secure protocols, "
            "firewall rules, and communication security."
        ),
    },

    "session_management": {
        "keywords": [
            "session management",
            "session hijacking",
            "session fixation",
            "session timeout",
            "session expiration",
            "session token",
            "session tokens",
            "session security",
            "session vulnerability",
            "session vulnerabilities",
            "insecure session",
            "session handling",
            "logout",
            "log out",
            "sessions remain active after logout",
            "session remains active after logout",
            "active after logout",
        ],
        "review_question": (
            "Are user sessions created, maintained, and terminated securely?"
        ),
        "recommended_check": (
            "Review session token generation, session expiration, "
            "secure cookie settings, session termination, "
            "and protection against session hijacking."
        ),
    },

    "transaction_security": {
        "keywords": [
            "transaction security",
            "financial transaction security",
            "transaction manipulation",
            "transaction tampering",
            "unauthorized transactions",
            "unauthorized transaction",
            "fraudulent transaction",
            "transaction fraud",
            "transaction integrity",
            "payment manipulation",
            "fund transfer security",
            "payment security",
            "transaction verification",
            "transaction vulnerability",
        ],
        "review_question": (
            "Are financial transactions protected against unauthorized "
            "access and manipulation?"
        ),
        "recommended_check": (
            "Review transaction authorization, transaction integrity, "
            "payment verification, fraud prevention, "
            "and protection against unauthorized transfers."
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
    "session_management": "high",
    "transaction_security": "high",

}


# ==================================================
# 3. SENTENCE PROCESSING
# ==================================================

def split_sentences(content: str) -> list:
    """Split content into independent observations."""

    sentences = re.split(r"(?<=[.!?])\s+", content)

    # Common verbs indicating a new observation or action.
    verbs = (
        r"uses?|stores?|has|have|lacks?|does|do|"
        r"is|are|was|were|allows?|exposes?|transmits?|"
        r"sends?|collects?|shares?|protects?|encrypts?|"
        r"hashes?|implements?|supports?|requires?|"
        r"provides?|disables?|enables?|fails?|"
        r"can|cannot|could|will|would|should|must|"
        r"may|might|can't|doesn't|don't"
    )

    observations = []

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        # First separate coordinated actions.
        clauses = re.split(
            rf",\s+and\s+(?="
            rf"(?:unauthorized users|users|customers|"
            rf"the system|the application|the website)"
            rf"\s+(?:can|could|will|would|should|must|"
            rf"may|might|have|has|do|does)\b)|"
            rf",\s*(?:and\s+)?(?={verbs}\b)|"
            rf"\s+and\s+(?={verbs}\b)",
            sentence,
            flags=re.IGNORECASE
        )

        for clause in clauses:

            clause = clause.strip(" ,;")

            if not clause:
                continue

            # Separate comma-separated issue descriptions.
            # Example:
            # weak password validation,
            # slow page loading,
            # confusing navigation.
            #
            # Preserve the initial subject where possible.

            issue_pattern = (
                r"(?i)"
                r",\s*(?:and\s+)?"
                r"(?=(?:(?:a|an|the)\s+)?(?:"
                r"weak|poor|slow|confusing|"
                r"complicated|insecure|missing|"
                r"broken|incorrect|failed|"
                r"unavailable|insufficient|"
                r"improper|inadequate|"
                r"frequent|delayed|"
                r"unclear|complex"
                r")\b)"
            )

            parts = re.split(issue_pattern, clause)

            for part in parts:

                part = part.strip(" ,;")

                if part:
                    observations.append(part)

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

    # Identify matching security categories.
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
        r"\bdoesn't\b",
        r"\bvulnerabilit(?:y|ies)\b",
        r"\bsecurity flaws?\b",
        r"\bsecurity weaknesses?\b",
        r"\bexploitable\b",
        r"\bhijacking\b",
        r"\bfixation\b",
        r"\btampering\b",
        r"\bmanipulation\b",
        r"\bfraudulent\b",
    ]

    is_potential_weakness = any(
        re.search(pattern, sentence_lower)
        for pattern in weakness_patterns
    )
        # --------------------------------------------------
    # Identify correctly implemented security controls
    # --------------------------------------------------

    positive_security_patterns = [
        r"\bsecure password hashing\b",
        r"\bpasswords? (?:are )?securely hashed\b",
        r"\bautomatically terminates? sessions? after logout\b",
        r"\bterminates? sessions? after logout\b",
        r"\bprotected using encryption\b",
        r"\bsecured using encryption\b",
        r"\binformation is encrypted\b",
        r"\bdata is encrypted\b",
    ]

    is_positive_security_control = any(
        re.search(pattern, sentence_lower)
        for pattern in positive_security_patterns
    )

    if is_positive_security_control and not is_potential_weakness:

        review_questions = [
            SECURITY_CATEGORIES[category]["review_question"]
            for category in matched_categories
        ]

        return {
            "observation": sentence,
            "security_area": matched_categories,
            "matched_keywords": matched_keywords,
            "priority": "informational",
            "review_question": review_questions,
            "recommended_check": (
                "Verify that the security control is correctly "
                "implemented, configured, and maintained."
            ),
            "status": "requires_review",
        }

    # --------------------------------------------------
    # Handle normal authentication mechanisms
    # --------------------------------------------------

    # A normal authentication feature is informational.
    # It is not automatically a confirmed vulnerability.

    if (
        "authentication" in matched_categories
        and not is_potential_weakness
        and not any(
            word in sentence_lower
            for word in [
                "weak password",
                "passwords stored without encryption",
                "passwords without encryption",
                "plaintext password",
                "plain text password",
            ]
        )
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

    priority_order = {
        "informational": 0,
        "low": 1,
        "medium": 2,
        "high": 3,
        "critical": 4,
    }

    priority = max(
        [
            SECURITY_PRIORITY.get(category, "medium")
            for category in matched_categories
        ],
        key=lambda value: priority_order.get(value, 0)
    )

    # Lack of login rate limiting is a potential
    # authentication weakness, not automatically critical.

    if (
        "rate limiting" in sentence_lower
        and any(
            word in sentence_lower
            for word in ["no ", "without", "missing", "does not"]
        )
    ):
        priority = "medium"

    # --------------------------------------------------
    # Generate review questions and recommendations
    # --------------------------------------------------

    review_questions = [
        SECURITY_CATEGORIES[category]["review_question"]
        for category in matched_categories
    ]

    recommended_checks = [
        SECURITY_CATEGORIES[category]["recommended_check"]
        for category in matched_categories
    ]

    return {
        "observation": sentence,
        "security_area": matched_categories,
        "matched_keywords": matched_keywords,
        "priority": priority,
        "review_question": review_questions,
        "recommended_check": recommended_checks,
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


import re


# ==================================================
# 1. UX CATEGORIES
# ==================================================

UX_CATEGORIES = {

    "usability": {
        "keywords": [
            "usability",
            "user friendly",
            "ease of use",
            "user interaction",
            "user satisfaction",
            "user journey",
            "user friction",
            "difficult to use",
            "complicated process",
            "too many steps",
            "task completion",
            "user drop-offs",
            "customer drop-offs",
            "customer satisfaction",
            "abandon their shopping carts",
            "abandon shopping carts",
            "abandoned shopping carts",
            "shopping cart abandonment",
            "cart abandonment",
            "checkout abandonment",
            "difficult checkout",
            "complicated checkout",
            "checkout process",
            "registration process",
            "complicated registration",
            "difficulty completing",
            "completing banking activities",
            "banking activities",
            "difficulty using",
            "difficult to complete",
            "hard to complete",
            "important tasks",
"complete important tasks",
"without assistance",
"task completion difficulties",
        ],
        "review_question": (
            "Can users complete their tasks easily and efficiently?"
        ),
        "recommended_check": (
            "Review task completion, interaction complexity, "
            "user feedback, checkout flow, and usability testing results."
        ),
    },

    "accessibility": {
        "keywords": [
            "accessibility",
            "screen reader",
            "keyboard navigation",
            "alt text",
            "color contrast",
            "wcag",
            "assistive technology",
            "inaccessible",
            "inaccessible content",
            "accessibility barriers",
            "keyboard controls",
            "keyboard accessibility",
            "screen readers",
"screen reader support",
"screen readers support",
        ],
        "review_question": (
            "Can users with different abilities access and use the application?"
        ),
        "recommended_check": (
            "Review keyboard accessibility, screen-reader compatibility, "
            "alternative text, color contrast, and accessibility standards."
        ),
    },

    "navigation": {
        "keywords": [
            "navigation",
            "menu",
            "navigation bar",
            "search functionality",
            "site structure",
            "page hierarchy",
            "confusing navigation",
            "difficult navigation",
            "hard to navigate",
        ],
        "review_question": (
            "Can users easily find the information they need?"
        ),
        "recommended_check": (
            "Review navigation menus, page hierarchy, search functionality, "
            "and movement between pages."
        ),
    },

    "interface_design": {
        "keywords": [
            "interface design",
            "user interface",
            "visual design",
            "interface",
            "design consistency",
            "ui design",
            "visual elements",
        ],
        "review_question": (
            "Is the interface visually consistent and easy to understand?"
        ),
        "recommended_check": (
            "Review visual hierarchy, typography, colors, component consistency, "
            "and interface organization."
        ),
    },

    "responsiveness": {
        "keywords": [
            "responsive",
            "responsive design",
            "mobile friendly",
            "mobile responsiveness",
            "screen size",
            "mobile layout",
            "cross-device",
            "mobile devices",
            "mobile screens",
            "small screens",
            "mobile display",
            "mobile phone screens",
            "does not fit mobile screens",
            "does not adapt to mobile devices",
        ],
        "review_question": (
            "Does the application work effectively across different devices "
            "and screen sizes?"
        ),
        "recommended_check": (
            "Review mobile, tablet, and desktop layouts, "
            "screen adaptation, and cross-device behavior."
        ),
    },

    "readability": {
        "keywords": [
            "readability",
            "font size",
            "typography",
            "text clarity",
            "content clarity",
            "line spacing",
            "content structure",
            "unreadable text",
            "text is unreadable",
            "difficult to read",
            "hard to read",
            "poor text readability",
            "small text",
            "text visibility",
            "unclear text",
        ],
        "review_question": (
            "Can users read and understand the presented information easily?"
        ),
        "recommended_check": (
            "Review font sizes, text contrast, line spacing, "
            "content organization, and information clarity."
        ),
    },

    "feedback_and_loading": {
        "keywords": [
            "loading time",
            "loading experience",
            "loading indicator",
            "loading progress",
            "progress indicator",
            "error message",
            "error messages",
            "unclear error messages",
            "system feedback",
            "response feedback",
            "waiting time",
            "long loading times",
            "slow loading",
            "loading indicators",
"loading progress indicators",
        ],
        "review_question": (
            "Does the application provide clear feedback and loading information?"
        ),
        "recommended_check": (
            "Review loading indicators, error messages, response feedback, "
            "and user communication during processing."
        ),
    },

    "transaction_experience": {
        "keywords": [
            "transaction delay",
            "transaction delays",
            "delayed transaction",
            "delayed transactions",
            "transfer delay",
            "transfer delays",
            "delayed transfer",
            "delayed transfers",
            "pending transaction",
            "pending transactions",
            "confusing transaction history",
            "transaction history",
            "incorrect transaction history",
            "missing transaction",
            "missing transactions",
            "failed transaction",
            "failed transactions",
            "payment failure",
            "payment failures",
            "transaction status",
            "unclear transaction status",
            "fund transfer",
            "fund transfers",
            "transaction details",
        ],
        "review_question": (
            "Can customers complete transactions and understand "
            "their transaction status and history easily?"
        ),
        "recommended_check": (
            "Review transaction completion time, transfer status, "
            "transaction history accuracy, payment failures, "
            "and clarity of transaction information."
        ),
    },

    "account_access_experience": {
        "keywords": [
            "unexpected logout",
            "unexpected logouts",
            "unexpectedly logged out",
            "frequent logout",
            "frequent logouts",
            "session expired unexpectedly",
            "session expires unexpectedly",
            "login difficulties",
            "difficulty logging in",
            "repeated login",
            "repeated logins",
            "app logout",
            "app logouts",
            "application logout",
            "application logouts",
            "logged out",
            "logout",
            "logouts",
            "account access",
            "account login",
            "terminates user sessions",
"terminate user sessions",
"session termination",
"session terminations",
"user session termination",
"unexpected session termination",
        ],
        "review_question": (
            "Can customers access and use their accounts without "
            "unexpected interruptions?"
        ),
        "recommended_check": (
            "Review login experience, unexpected session termination, "
            "session timeout behavior, and account access continuity."
        ),
    },

    "notification_experience": {
        "keywords": [
            "delayed notification",
            "delayed notifications",
            "notification delay",
            "notification delays",
            "missing notification",
            "missing notifications",
            "notification not received",
            "notifications not received",
            "late notification",
            "late notifications",
            "unclear notifications",
            "confusing notifications",
            "notification reliability",
            "notification",
            "notifications",
            "alerts",
            "alert delivery",
        ],
        "review_question": (
            "Do customers receive timely and understandable notifications "
            "about important account activities?"
        ),
        "recommended_check": (
            "Review notification delivery time, notification accuracy, "
            "message clarity, and reliability of customer alerts."
        ),
    },
}


# ==================================================
# 2. UX PRIORITY LEVELS
# ==================================================

# Preliminary category-based defaults, not verified severity measurements.

UX_PRIORITY = {
    "usability": "high",
    "accessibility": "high",
    "navigation": "medium",
    "interface_design": "low",
    "responsiveness": "medium",
    "readability": "medium",
    "feedback_and_loading": "high",
    "transaction_experience": "high",
    "account_access_experience": "high",
    "notification_experience": "medium",
}


# ==================================================
# 3. UX ISSUE INDICATORS
# ==================================================


UX_ISSUE_INDICATORS = [
    "experience",
    "experiences",
    "problem",
    "problems",
    "issue",
    "issues",
    "difficulty",
    "difficulties",
    "difficult",
    "confusing",
    "confusingly",
    "delayed",
    "delay",
    "delays",
    "failed",
    "failure",
    "failures",
    "missing",
    "unexpected",
    "unresponsive",
    "slow",
    "poor",
    "frustrated",
    "frustrating",
    "frustration",
    "dissatisfied",
    "inconvenient",
    "unclear",
    "inaccurate",
    "incorrect",
    "frequent",
    "unreliable",
    "not received",
    "not working",
    "not functioning",
    "unable to",
    "cannot",
    "could not",
    "fails",
    "failure to",
    "unreadable",
    "inaccessible",
    "hard to read",
    "difficult to read",
    "hard to navigate",
    "does not fit",
    "doesn't fit",
    "does not adapt",
    "doesn't adapt",
    "does not display properly",
    "does not work on mobile",
    "not mobile friendly",

    # Additional negative expressions
    "too many steps",
    "too many clicks",
    "cannot complete",
    "unable to complete",
    "without assistance",
    "does not support",
    "doesn't support",
    "not supported",
    "inconsistent",
    "poorly organized",
    "too small",
    "not large enough",
    "does not display",
    "doesn't display",
    "not displayed",
    "not showing",
    "not shown",
    "logged out",
    "terminates",
    "terminated",
    "not receive",
    "do not receive",
    "does not receive",
    "doesn't receive",
]


# ==================================================
# 4. SENTENCE SPLITTING
# ==================================================

def split_sentences(content: str) -> list:
    """Split content into individual sentences."""

    return [
        sentence.strip()
        for sentence in re.split(r"(?<=[.!?])\s+", content)
        if sentence.strip()
    ]


# ==================================================
# 5. ISSUE CLAUSE SPLITTING
# ==================================================

def split_issue_clauses(sentence: str) -> list:
    """
    Separate multiple issues connected by commas,
    semicolons, and coordinating conjunctions.
    """

    clauses = re.split(
        r"\s*[,;]\s*|\s+\band\b\s+|\s+\bor\b\s+",
        sentence,
        flags=re.IGNORECASE
    )

    cleaned_clauses = []

    for index, clause in enumerate(clauses):

        clause = clause.strip()

        if index > 0:
            clause = re.sub(
                r"^(?:and|or)\s+",
                "",
                clause,
                flags=re.IGNORECASE
            )

        if clause:
            cleaned_clauses.append(clause)

    return cleaned_clauses


# ==================================================
# 6. FIND MATCHING UX CATEGORIES
# ==================================================

def find_categories(text: str) -> dict:
    """Find UX categories and their matching keywords."""

    text_lower = text.lower()

    matched = {}

    for category, details in UX_CATEGORIES.items():

        matches = [
            keyword
            for keyword in details["keywords"]
            if re.search(
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
                text_lower
            )
        ]

        if matches:
            matched[category] = list(dict.fromkeys(matches))

    return matched


# ==================================================
# 7. CHECK UX ISSUE INDICATORS
# ==================================================

def has_issue_indicator(text: str) -> bool:
    """Check whether a clause indicates a potential UX issue."""

    text_lower = text.lower()

    return any(
        re.search(
            r"(?<!\w)" + re.escape(indicator) + r"(?!\w)",
            text_lower
        )
        for indicator in UX_ISSUE_INDICATORS
    )


# ==================================================
# 8. CREATE UX FINDING
# ==================================================

def create_finding(
    observation: str,
    category: str,
    keywords: list,
    source_context: str
) -> dict:
    """Create a UX finding with its original source context."""

    details = UX_CATEGORIES[category]

    return {
        "observation": observation,
        "source_context": source_context,
        "ux_area": [category],
        "matched_keywords": keywords,
        "priority": UX_PRIORITY.get(category, "medium"),
        "review_question": details["review_question"],
        "recommended_check": details["recommended_check"],
        "status": "requires_review",
    }


# ==================================================
# 9. UX ANALYSIS AGENT
# ==================================================

def ux_analysis_agent(content: str) -> dict:
    """
    Identify separate UX issues, extract concise observations,
    and preserve the original sentence as supporting context.
    """

    if not isinstance(content, str) or not content.strip():

        return {
            "agent": "ux_analysis",
            "total_findings": 0,
            "findings": [],
            "note": "No valid UX content was provided.",
        }

    findings = []

    seen_findings = set()

    for sentence in split_sentences(content):

        clauses = split_issue_clauses(sentence)

        for clause in clauses:

            matched_categories = find_categories(clause)

            if not matched_categories:
                continue

            if not has_issue_indicator(clause):
                continue

            observation = clause.strip()

            for category, keywords in matched_categories.items():

                unique_key = (
                    observation.lower(),
                    category
                )

                if unique_key in seen_findings:
                    continue

                seen_findings.add(unique_key)

                finding = create_finding(
                    observation=observation,
                    category=category,
                    keywords=keywords,
                    source_context=sentence
                )

                findings.append(finding)

    return {
        "agent": "ux_analysis",
        "total_findings": len(findings),
        "findings": findings,
        "note": (
            "The agent identifies user-experience-related information and "
            "generates preliminary review suggestions. Each observation "
            "retains its original sentence as source context. These findings "
            "are not verified UX problems or usability test results. "
            "Priority levels are preliminary category-based review defaults."
        ),
    }


import re
from functools import lru_cache

from sentence_transformers import SentenceTransformer, util


# ==================================================
# 1. UX CATEGORIES
# ==================================================

UX_CATEGORIES = {
    "usability": {
        "keywords": [
            "usability", "user friendly", "ease of use",
            "user interaction", "user satisfaction",
            "user journey", "user friction", "difficult to use",
            "complicated process", "too many steps",
            "task completion", "user drop-offs",
            "customer drop-offs", "customer satisfaction",
            "abandon their shopping carts", "abandon shopping carts",
            "abandoned shopping carts", "shopping cart abandonment",
            "cart abandonment", "checkout abandonment",
            "difficult checkout", "complicated checkout",
            "checkout process", "registration process",
            "complicated registration", "difficulty completing",
            "completing banking activities", "banking activities",
            "difficulty using", "difficult to complete",
            "hard to complete", "important tasks",
            "complete important tasks", "without assistance",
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
            "accessibility", "screen reader", "keyboard navigation",
            "alt text", "color contrast", "wcag",
            "assistive technology", "inaccessible",
            "inaccessible content", "accessibility barriers",
            "keyboard controls", "keyboard accessibility",
            "screen readers", "screen reader support",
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
            "navigation", "menu", "navigation bar",
            "search functionality", "site structure",
            "page hierarchy", "confusing navigation",
            "difficult navigation", "hard to navigate",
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
            "interface design", "user interface", "visual design",
            "interface", "design consistency", "ui design",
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
            "responsive", "responsive design", "mobile friendly",
            "mobile responsiveness", "screen size", "mobile layout",
            "cross-device", "mobile devices", "mobile screens",
            "small screens", "mobile display", "mobile phone screens",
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
            "readability", "font size", "typography", "text clarity",
            "content clarity", "line spacing", "content structure",
            "unreadable text", "text is unreadable",
            "difficult to read", "hard to read",
            "poor text readability", "small text",
            "text visibility", "unclear text",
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
            "loading time", "loading experience", "loading indicator",
            "loading progress", "progress indicator", "error message",
            "error messages", "unclear error messages", "system feedback",
            "response feedback", "waiting time", "long loading times",
            "slow loading", "loading indicators",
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
            "transaction delay", "transaction delays",
            "delayed transaction", "delayed transactions",
            "transfer delay", "transfer delays",
            "delayed transfer", "delayed transfers",
            "pending transaction", "pending transactions",
            "confusing transaction history", "transaction history",
            "incorrect transaction history", "missing transaction",
            "missing transactions", "failed transaction",
            "failed transactions", "payment failure",
            "payment failures", "transaction status",
            "unclear transaction status", "fund transfer",
            "fund transfers", "transaction details",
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
            "unexpected logout", "unexpected logouts",
            "unexpectedly logged out", "frequent logout",
            "frequent logouts", "session expired unexpectedly",
            "session expires unexpectedly", "login difficulties",
            "difficulty logging in", "repeated login",
            "repeated logins", "app logout", "app logouts",
            "application logout", "application logouts",
            "logged out", "logout", "logouts",
            "account access", "account login",
            "terminates user sessions",
            "terminate user sessions",
            "session termination", "session terminations",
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
            "delayed notification", "delayed notifications",
            "notification delay", "notification delays",
            "missing notification", "missing notifications",
            "notification not received", "notifications not received",
            "late notification", "late notifications",
            "unclear notifications", "confusing notifications",
            "notification reliability", "notification",
            "notifications", "alerts", "alert delivery",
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
    "experience", "experiences", "problem", "problems",
    "issue", "issues", "difficulty", "difficulties",
    "difficult", "confusing", "confusingly",
    "delayed", "delay", "delays", "failed",
    "failure", "failures", "missing", "unexpected",
    "unresponsive", "slow", "poor", "frustrated",
    "frustrating", "frustration", "dissatisfied",
    "inconvenient", "unclear", "inaccurate",
    "incorrect", "frequent", "unreliable",
    "not received", "not working", "not functioning",
    "unable to", "cannot", "could not", "fails",
    "failure to", "unreadable", "inaccessible",
    "hard to read", "difficult to read",
    "hard to navigate", "does not fit",
    "doesn't fit", "does not adapt",
    "doesn't adapt", "does not display properly",
    "does not work on mobile", "not mobile friendly",
    "too many steps", "too many clicks",
    "cannot complete", "unable to complete",
    "without assistance", "does not support",
    "doesn't support", "not supported",
    "inconsistent", "poorly organized",
    "too small", "not large enough",
    "does not display", "doesn't display",
    "not displayed", "not showing", "not shown",
    "logged out", "terminates", "terminated",
    "not receive", "do not receive",
    "does not receive", "doesn't receive",
]


# ==================================================
# 4. SEMANTIC MODEL CONFIGURATION
# ==================================================

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

UX_THRESHOLDS = {
    "usability": 0.37,
    "accessibility": 0.50,
    "navigation": 0.40,
    "interface_design": 0.48,
    "responsiveness": 0.50,
    "readability": 0.50,
    "feedback_and_loading": 0.40,
    "transaction_experience": 0.40,
    "account_access_experience": 0.40,
    "notification_experience": 0.38,
}


# ==================================================
# 5. UX CATEGORY DESCRIPTIONS
# ==================================================

UX_CATEGORY_DESCRIPTIONS = {
    "usability": (
        "Difficulty completing tasks, complicated workflows, unnecessary "
        "steps, too many clicks, confusing interactions, and problems "
        "using application features."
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
# 6. CATEGORY-SPECIFIC UX ISSUE EVIDENCE
# ==================================================


UX_EVIDENCE_PATTERNS = {
    "usability": [
        r"unnecessary interactions",
        r"repeated attempts to finish",
        r"leave .* process before reaching confirmation",
        r"too many steps",
        r"too many clicks",
        r"difficult to complete",
        r"cannot complete",
        r"complicated workflow",
        r"struggle(?:s|d)? to figure out",
        r"struggle(?:s|d)? to begin",
        r"unnecessarily complicated",
        r"unnecessary effort",
        r"difficult to begin",
    ],

    "accessibility": [
        r"spoken page descriptions",
        r"screen readers?",
        r"assistive (?:software|technology|devices)",
        r"keyboard-only operation",
        r"keyboard navigation",
        r"no text alternatives?",
        r"missing alternative text",
        r"lack(?:s|ing)? alternative text",
        r"without alternative text",
        r"cannot be reached using keyboard",
        r"cannot identify the purpose of .* fields",
        r"prevents assistive devices",
        r"colour contrast",
        r"color contrast",
        r"(?:foreground and background|background and foreground).*difficult to distinguish",
        r"shades make .* labels difficult to distinguish",
    ],

    "navigation": [
        r"get lost while moving",
        r"difficult to locate",
        r"unrelated pages instead of",
        r"cannot determine which section",
        r"hierarchy of links",
        r"unable to find",
        r"difficult to find",
        r"confusing menu structure",
        r"buried .* levels below",
        r"buried .* main menu",
    ],

    "interface_design": [
        r"inconsistent spacing between components",
        r"spacing and alignment of components vary unpredictably",
        r"spacing and alignment of components vary",
        r"different visual conventions",
        r"layout appears crowded",
        r"competing for attention",
        r"visually indistinguishable",
        r"spacing and alignment .* vary",
        r"visual presentation lacks",
        r"conflicting styles",
        r"inconsistent visual",
        r"overlapping elements",
        r"spacing and alignment .* unpredictably",
        r"components .* vary unpredictably",
    ],

    "responsiveness": [
        r"extend beyond the visible",
        r"move sideways",
        r"horizontal scrolling",
        r"layout remains unchanged",
        r"compact mobile displays",
        r"small screens",
        r"does not adapt",
        r"screen overflow",
        r"content is cut off",
        r"controls overlap .* narrow",
        r"overlap .* browser window becomes narrow",
        r"arrangement breaks .* orientation",
        r"layout breaks .* orientation",
        r"orientation changes",
    ],

    "readability": [
        r"paragraphs blend together",
        r"insufficient separation between lines",
        r"typeface .* uncomfortable",
        r"text blends into .* background",
        r"no headings or visual breaks",
        r"hard to understand",
        r"strains the reader",
        r"difficult to distinguish text",
        r"tiny font",
        r"poor typography",
        r"long blocks .* no headings",
        r"long blocks .* visual breaks",
    ],

    "feedback_and_loading": [
        r"no indication that anything happened",
        r"without an explanation of what went wrong",
        r"no visible indication",
        r"does not confirm .* completion",
        r"no useful recovery guidance",
        r"missing loading indicator",
        r"no confirmation",
        r"no feedback",
        r"without knowing whether .* request is still being handled",
        r"left waiting without knowing",
    ],

    "transaction_experience": [
        r"appears as pending .* long period",
        r"receipt differs from .* amount charged",
        r"charged twice",
        r"purchases disappear .* payment records",
        r"transfer status remains unresolved",
        r"payment failed",
        r"transaction .* unsuccessful",
        r"incorrect payment status",
        r"payment process stops before .* final confirmation",
        r"payment process stops .* confirmation",
    ],

    "account_access_experience": [
        r"password recovery .* regain access",
        r"lose their authenticated state",
        r"unexpectedly logged out",
        r"cannot sign in",
        r"unable to sign in",
        r"login .* fail",
        r"session .* terminated",
        r"repeatedly enter their credentials",
        r"repeatedly .* credentials",
        r"unexpectedly ends .* login session",
        r"unexpectedly ends .* session",
        r"rejects valid credentials",
        r"cannot regain access",
        r"authentication session is interrupted",
    ],

    "notification_experience": [
        r"reminders .* already been cancelled",
        r"announcements .* not delivered",
        r"notifications? .* not delivered",
        r"notifications? .* not received",
        r"alerts? .* delayed",
        r"notifications? .* delayed",
        r"missing notifications?",
        r"incorrect notifications?",
        r"alerts? .* long after",
        r"notification center omits",
        r"repeated alerts",
        r"messages do not identify .* event",
        r"messages don't identify .* event",
        r"alerts? .* do not identify",
    ],
}

# ==================================================
# 7. POSITIVE EXPERIENCE PATTERNS
# ==================================================

UX_POSITIVE_PATTERNS = [
    r"finish .* quickly",
    r"very little effort",
    r"without external help",
    r"complete .* efficiently",
    r"consistent visual language",
    r"resize proportionally",
    r"alerts arrive promptly",
    r"accurately describe",
    r"clear history of previous alerts",
]


# ==================================================
# 8. LOAD SEMANTIC MODEL ONCE
# ==================================================

print("Loading UX semantic model...")

model = SentenceTransformer(MODEL_NAME)

CATEGORY_NAMES = list(UX_CATEGORY_DESCRIPTIONS.keys())

CATEGORY_DESCRIPTIONS = [
    UX_CATEGORY_DESCRIPTIONS[name]
    for name in CATEGORY_NAMES
]

CATEGORY_EMBEDDINGS = model.encode(
    CATEGORY_DESCRIPTIONS,
    convert_to_tensor=True,
    normalize_embeddings=True
)

print("UX semantic model loaded successfully.")


# ==================================================
# 9. SENTENCE SPLITTING
# ==================================================

def split_sentences(content: str) -> list:
    """Split content into individual sentences."""

    return [
        sentence.strip()
        for sentence in re.split(
            r"(?<=[.!?])\s+",
            content
        )
        if sentence.strip()
    ]


# ==================================================
# 10. ISSUE CLAUSE SPLITTING
# ==================================================

def split_issue_clauses(sentence: str) -> list:
    """Split sentences into smaller issue-related clauses."""

    clauses = re.split(
        r"\s*[,;]\s*|\s+\bor\b\s+",
        sentence,
        flags=re.IGNORECASE
    )

    cleaned_clauses = []

    for clause in clauses:
        clause = clause.strip()

        # Remove leading conjunctions left after splitting
        clause = re.sub(r"^(and|but)\s+", "", clause, flags=re.IGNORECASE)

        if clause:
            cleaned_clauses.append(clause)

    return cleaned_clauses

# ==================================================
# 11. KEYWORD CATEGORY DETECTION
# ==================================================

def find_categories(text: str) -> dict:
    """Find UX categories using keyword matching."""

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
# 12. ISSUE INDICATOR CHECK
# ==================================================

def has_issue_indicator(text: str) -> bool:
    """Identify explicit negative UX expressions."""

    text_lower = text.lower()

    negative_patterns = [
        r"\bnot\s+\w+",
        r"\bno\s+\w+",
        r"\bunable\s+to\b",
        r"\bcannot\b",
        r"\bcan't\b",
        r"\bcould\s+not\b",
        r"\bstruggle(?:s|d)?\s+to\b",
        r"\bfail(?:s|ed|ure)?\b",
        r"\btoo\s+\w+",
        r"\bwithout\s+\w+",
        r"\bdoes(?:n't|\s+not)\s+\w+",
        r"\bnever\b",
        r"\bmissing\b",
        r"\bpoor(?:ly)?\b",
        r"\bdifficult(?:y)?\b",
        r"\bproblem(?:s)?\b",
        r"\bissue(?:s)?\b",
        r"\bconfusing\b",
        r"\bunusable\b",
        r"\binconsistent\b",
        r"\bunresponsive\b",
        r"\bdelayed\b",
        r"\bslow\b",
        r"\binaccessible\b",
        r"\bcharged twice\b",
        r"\bget lost\b",
        r"\bdisappear\b",
        r"\bdisappears\b",
        r"\bextend beyond\b",
        r"\bcompeting for attention\b",
        r"\bstrains\b",
    ]

    if any(
        re.search(pattern, text_lower)
        for pattern in negative_patterns
    ):
        return True

    return any(
        re.search(
            r"(?<!\w)" + re.escape(indicator) + r"(?!\w)",
            text_lower
        )
        for indicator in UX_ISSUE_INDICATORS
    )


# ==================================================
# 13. POSITIVE EXPERIENCE DETECTION
# ==================================================

def has_positive_experience_indicator(text: str) -> bool:
    """Identify clearly positive UX statements."""

    text_lower = text.lower()

    return any(
        re.search(pattern, text_lower)
        for pattern in UX_POSITIVE_PATTERNS
    )


# ==================================================
# 14. CATEGORY-SPECIFIC EVIDENCE DETECTION
# ==================================================

def detect_category_evidence(text: str) -> dict:
    """Find category-specific expressions indicating UX problems."""

    text_lower = text.lower()

    detected = {}

    for category, patterns in UX_EVIDENCE_PATTERNS.items():

        matches = [
            pattern
            for pattern in patterns
            if re.search(pattern, text_lower)
        ]

        if matches:
            detected[category] = matches

    return detected


# ==================================================
# 15. SEMANTIC CATEGORY DETECTION
# ==================================================

@lru_cache(maxsize=512)
def detect_semantic_categories(text: str) -> dict:
    """Calculate semantic similarity against UX category descriptions."""

    text_embedding = model.encode(
        text,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    similarities = util.cos_sim(
        text_embedding,
        CATEGORY_EMBEDDINGS
    )[0]

    results = {}

    for index, score in enumerate(similarities):

        category = CATEGORY_NAMES[index]

        similarity_score = float(score)

        results[category] = round(
            similarity_score,
            4
        )

    return results


# ==================================================
# 16. COMBINED UX CATEGORY DETECTION
# ==================================================

def detect_ux_categories(text: str) -> dict:
    """
    Combine keyword matching, semantic similarity,
    category-specific evidence and positive filtering.

    Explicit category-specific evidence has priority.
    """

    keyword_matches = find_categories(text)

    semantic_scores = detect_semantic_categories(text)

    issue_present = has_issue_indicator(text)

    evidence_matches = detect_category_evidence(text)

    detected = {}

    highest_score = max(semantic_scores.values())

    positive_experience = has_positive_experience_indicator(text)

    for category in CATEGORY_NAMES:

        score = semantic_scores[category]

        threshold = UX_THRESHOLDS[category]

        has_keyword = category in keyword_matches

        has_evidence = category in evidence_matches

        # Explicit category-specific evidence.
        explicit_issue = has_evidence

        # Semantic threshold.
        semantic_match = score >= threshold

        # Avoid unrelated secondary semantic matches.
        secondary_match = (
            highest_score - score
        ) <= 0.08

        # Semantic detection requires supporting evidence.
        supported_semantic_match = (
            semantic_match
            and secondary_match
            and has_keyword
            and issue_present
        )

        # Explicit category evidence takes priority.
        if explicit_issue:

            detected[category] = {
                "similarity": score,
                "threshold": threshold,
                "matched_keywords": keyword_matches.get(
                    category, []
                ),
                "matched_evidence": evidence_matches[category],
                "detection_method": "category_specific_evidence",
            }

            continue

        # Avoid treating positive statements as complaints
        # when no explicit category-specific issue exists.
        if positive_experience:
            continue

        if supported_semantic_match:

            detected[category] = {
                "similarity": score,
                "threshold": threshold,
                "matched_keywords": keyword_matches.get(
                    category, []
                ),
                "detection_method": (
                    "keyword_and_semantic"
                ),
            }

    return detected


# ==================================================
# 17. CREATE UX FINDING
# ==================================================

def create_finding(
    observation: str,
    category: str,
    detection_details: dict,
    source_context: str
) -> dict:
    """Create a structured UX finding."""

    details = UX_CATEGORIES[category]

    return {
        "observation": observation,
        "source_context": source_context,
        "ux_area": [category],
        "matched_keywords": detection_details["matched_keywords"],
        "semantic_similarity": detection_details["similarity"],
        "semantic_threshold": detection_details["threshold"],
        "detection_method": detection_details["detection_method"],
        "priority": UX_PRIORITY.get(category, "medium"),
        "review_question": details["review_question"],
        "recommended_check": details["recommended_check"],
        "status": "requires_review",
    }


# ==================================================
# 18. UX ANALYSIS AGENT
# ==================================================

def ux_analysis_agent(content: str) -> dict:
    """Analyze website or application content for UX concerns."""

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

            detected_categories = detect_ux_categories(clause)

            if not detected_categories:
                continue

            observation = clause.strip()

            for category, details in detected_categories.items():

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
                    detection_details=details,
                    source_context=sentence
                )

                findings.append(finding)

    return {
        "agent": "ux_analysis",
        "total_findings": len(findings),
        "findings": findings,
        "note": (
            "The agent uses keyword matching, semantic similarity, "
            "and category-specific evidence to identify potential "
            "user-experience concerns. Findings retain their original "
            "source context and are preliminary suggestions requiring "
            "human review."
        ),
    }

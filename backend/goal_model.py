
import re
from sentence_transformers import SentenceTransformer, util


# ==================================================
# 1. KEYWORD DATABASE
# ==================================================

GOAL_KEYWORDS = {
    "security": [
        "security", "cybersecurity", "vulnerability",
        "vulnerabilities", "attack", "attacks",
        "authentication", "authorization", "password",
        "encryption", "access control", "privacy",
        "sql injection", "session hijacking",
        "session management", "cross-site scripting",
        "cross site scripting", "xss",
        "cross-site request forgery", "csrf",
        "multi-factor authentication", "firewall",
        "network security", "account recovery",
        "security logging", "sensitive data",
        "confidential information", "secure communication",
        "authentication tokens", "unauthorized access",
        "data protection", "brute force",
        "brute-force", "login attempts", "login protection",
        "insecure direct object reference", "idor",
        "session expiration", "session timeout",
        "sessions expire after inactivity",
        "session expires after inactivity",
        "session inactivity timeout",
        "inactive session timeout",
        "user permissions", "restricted resources",
        "malicious file uploads", "file upload security",
        "suspicious login", "password reset",
        "access restriction", "privilege escalation",
        "account takeover",
        "access another user's account",
        "changing user id",
        "change user id",
        "user id manipulation",
        "customer account access",
        "private customer information",
        "customer data exposure",
        "internal paths",
        "internal server paths",
        "database query manipulation",
        "query manipulation",
        "input field injection",
        "api key exposure",
        "exposed api keys",
        "exposed employee details",
        "employee data exposure",
        "information disclosure",
        "sensitive information exposure",
        "data leakage",
        "data exposure",
        "manipulate database queries",
        "malicious database queries",
        "malicious input",
        "input manipulation",
        "injection attack",
        "database injection",
        "sql query injection",
        "unauthorized account access",
        "broken access control",
        "insecure object reference",
        "sensitive information disclosure",
        "api key leakage",
        "exposed api key",
        "internal information disclosure",
        "changing the user id",
        "change the user id",
        "changing user identifiers",
        "another customer's account",
        "another customer account",
        "access another customer's account",
        "check access permissions",
        "access permissions",
        "api request authorization",
        "authorization on every request",
        "expose api keys",
        "exposing api keys",
        "frontend source code",
        "secrets in frontend code",
        "client-side secrets",
        "credential exposure"
    ],

    "business": [
        "business", "revenue", "profit", "profitability",
        "market", "sales", "growth",
        "business model", "pricing", "investment",
        "financial", "financial sustainability",
        "subscription", "recurring revenue",
        "customer retention", "competitive position",
        "business expansion", "operating costs",
        "customer acquisition", "marketing strategy",
        "revenue diversification", "customer churn",
        "monetization", "customer lifetime value",
        "market opportunities", "financial performance",
        "commercial value", "commercial benefits",
        "return on investment", "roi",
        "new regions", "market entry",
        "competitive advantage", "financial risks",
        "long-term profitability", "income generation",
        "pricing strategy", "customer lifetime",
        "market share", "business sustainability",
        "freemium",
        "freemium model",
        "monetization model",
        "revenue model",
        "pricing model",
        "business viability",
        "commercial feasibility"
    ],

    "technical": [
        "technical", "architecture", "api", "rest api",
        "database", "database design", "integration",
        "system performance", "performance", "backend",
        "infrastructure", "scalability",
        "software components", "modularity",
        "backend service", "horizontal scaling",
        "vertical scaling", "error handling",
        "caching", "cache", "load balancing",

        # External and third-party service integrations
        "external service integration",
        "external service integrations",
        "third-party service integration",
        "third-party service integrations",
        "third party service integration",
        "third party service integrations",
        "service integration reliability",
        "api integration reliability",
        "integration reliability",
        "integrated services",
        "service dependencies",
        "external api reliability",
        "external apis",
        "backend service integration",
        "backend service integrations",

        "data processing",
        "deployment architecture", "system bottlenecks",
        "codebase", "code maintainability",
        "resource utilization", "api endpoints",
        "database optimization", "query optimization",
        "system reliability", "software engineering",
        "application deployment", "concurrent requests",
        "memory management", "network timeouts",
        "message queue", "containerization",
        "api versioning", "file storage",
        "file retrieval", "fault tolerance",
        "service communication", "database queries",
        "server requests", "system architecture",
        "application services", "request handling",
        "storage efficiency", "service reliability",

        # V3.4: Technical classification improvements
        "thousands of users",
        "multiple concurrent users",
        "application scalability",
        "synchronous processing",
        "asynchronous processing",
        "memory consumption",
        "memory usage",
        "memory leak",
        "cpu usage",
        "cpu utilization",
        "memory monitoring",
        "system resource monitoring",
        "resource monitoring",
        "performance monitoring"
    ],

    "user_experience": [
        "user experience", "usability", "navigation",
        "accessibility", "interface", "interface design",
        "visual design", "responsive", "layout",
        "readability", "user interface", "user interaction",
        "task completion", "interface elements",
        "labels and instructions", "keyboard accessibility",
        "keyboard navigation", "text readability",
        "navigation feedback", "interactive elements",
        "user onboarding", "error messages", "colors",
        "typography", "mobile screens", "mobile devices",
        "finding information", "important information",
        "user feedback", "interaction flow",
        "browsing experience", "visual appearance",
        "ease of use", "user satisfaction",
        "interface consistency", "website usability",
        "user tasks", "first-time visitors",
        "homepage clarity", "form guidance",
        "visually noticeable", "loading indicators",
        "undo actions", "page layouts",
        "checkout process", "clear icons",
        "help section", "confirmation messages",
        "registration process", "search experience",
        "finding relevant content", "visual prominence",
        "form fields", "user guidance",
        "registration form",
        "too many details",
        "user effort",
        "reduce user effort",
        "reduce the steps",
        "fewer steps",
        "task completion time",
        "progress feedback",
        "loading progress",
        "loading progress indicator",
        "progress indicator",
        "form complexity",
        "form completion",
        "interaction simplicity",
        "user friction",
        "friction points",
        "ease of completing tasks",

        # Normal customer perspective
        "normal customer",
        "customer perspective",
        "customer point of view",
        "customer concerns",
        "customer needs",
        "customer satisfaction",
        "customer trust",
        "ease of using the application",
        "convenience",
        "transaction experience",
        "banking experience",
        "customer frustration",
        "service reliability",
        "notification reliability",
        "transaction delays",
        "confusing transaction history",
        "unexpected logout",
        "ease of completing transactions"
    ]
}


# ==================================================
# 2. SEMANTIC GOAL DESCRIPTIONS
# ==================================================

GOAL_DESCRIPTIONS = {

    "security": (
        "Cybersecurity, information security and application security assessment. "
        "Identify security threats, vulnerabilities and risks involving "
        "unauthorized access, account takeover, changing user identifiers, "
        "broken access control, insecure direct object references, "
        "authentication, authorization, SQL injection, malicious input, "
        "cross-site scripting, exposed API keys, sensitive information disclosure, "
        "private customer data exposure, employee data leakage, password attacks, "
        "session weaknesses, privilege escalation and data protection. "
        "Determine whether systems, accounts, APIs and information are protected "
        "against attackers and unauthorized users."
    ),

    "business": (
        "Business strategy, commercial viability and financial analysis. "
        "Evaluate whether a product or software can generate revenue, "
        "achieve profitability and succeed in the market. Analyze business "
        "models, freemium models, subscriptions, pricing strategies, "
        "monetization, revenue models, customer acquisition, customer retention, "
        "market demand, market opportunities, competitive positioning, "
        "investment returns, operating costs, financial sustainability "
        "and business growth. Focus on commercial decisions and economic value."
    ),

    "technical": (
        "Software engineering, programming, system architecture and technical "
        "implementation analysis. Evaluate how software systems are designed, "
        "developed, deployed and maintained. Analyze APIs, backend services, "
        "database design, database queries, system performance, scalability, "
        "infrastructure, caching, load balancing, memory management, "
        "concurrent requests, network timeouts, containerization, "
        "service communication, fault tolerance, code maintainability "
        "and software reliability. Focus on implementation and engineering "
        "rather than commercial strategy or user interaction."
    ),

    "user_experience": (
        "User experience, usability, customer experience and "
        "human-computer interaction evaluation. Analyze an application "
        "from the perspective of a normal customer or everyday user. "
        "Understand customer needs, expectations, satisfaction, trust, "
        "convenience and frustration when using a product or service. "
        "Evaluate navigation, accessibility, visual design, registration "
        "forms, transaction experience, transaction delays, confusing "
        "transaction history, unexpected logouts, notification reliability, "
        "service reliability, user effort, task completion, interaction flow, "
        "readability, interface consistency, clear instructions, error "
        "messages and ease of use. Focus on how comfortably, confidently "
        "and effectively customers can use the application."
    ),

    "general": (
        "General-purpose information analysis without a specific security, "
        "business, technical or user experience objective. Provide a neutral "
        "overview, summarize supplied information, explain the overall subject, "
        "identify major points, describe the content as a whole and provide "
        "a balanced explanation. Use this category when the request does not "
        "clearly seek a specialized assessment, technical implementation, "
        "commercial evaluation or usability analysis."
    )
}


# ==================================================
# 3. LOAD SEMANTIC MODEL
# ==================================================

_model = None
_goal_embeddings = None


def load_semantic_model():

    global _model, _goal_embeddings

    if _model is None:

        print("Loading semantic model...")

        _model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        descriptions = list(GOAL_DESCRIPTIONS.values())

        # Safety check: every description must be a string.
        if not all(isinstance(description, str) for description in descriptions):
            raise TypeError(
                "Every value in GOAL_DESCRIPTIONS must be a string."
            )

        _goal_embeddings = _model.encode(
            descriptions,
            convert_to_tensor=True,
            normalize_embeddings=True
        )

        print("Semantic model loaded successfully.")

    return _model, _goal_embeddings


# ==================================================
# 4. HELPER FUNCTION
# ==================================================

def normalize_weights(scores):

    total = sum(scores.values())

    if total <= 0:
        return {}

    weights = {
        goal: round(score / total, 2)
        for goal, score in scores.items()
        if score > 0
    }

    if weights:

        primary_goal = max(weights, key=weights.get)

        difference = round(1.0 - sum(weights.values()), 2)

        weights[primary_goal] = round(
            weights[primary_goal] + difference, 2
        )

    return weights


# ==================================================
# 5. KEYWORD-BASED GOAL DETECTION
# ==================================================

def detect_goals_keyword(user_query):

    query = user_query.lower()

    scores = {}

    for goal, keywords in GOAL_KEYWORDS.items():

        count = 0

        for keyword in keywords:

            pattern = (
                r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"
            )

            if re.search(pattern, query):
                count += 1

        scores[goal] = count

    total = sum(scores.values())

    if total == 0:

        return {
            "primary_goal": "general",
            "goal_weights": {"general": 1.0},
            "method": "keyword",
            "keyword_scores": scores
        }

    weights = normalize_weights(scores)

    primary_goal = max(scores, key=scores.get)

    return {
        "primary_goal": primary_goal,
        "goal_weights": weights,
        "method": "keyword",
        "keyword_scores": scores
    }


# ==================================================
# 6. SEMANTIC-BASED GOAL DETECTION
# ==================================================

def detect_goals_semantic(user_query):

    model, goal_embeddings = load_semantic_model()

    query_embedding = model.encode(
        user_query,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    similarities = util.cos_sim(
        query_embedding,
        goal_embeddings
    )[0]

    goals = list(GOAL_DESCRIPTIONS.keys())

    semantic_scores = {
        goal: round(float(similarities[index]), 4)
        for index, goal in enumerate(goals)
    }

    primary_goal = max(
        semantic_scores,
        key=semantic_scores.get
    )

    return {
        "primary_goal": primary_goal,
        "goal_weights": normalize_weights({
            primary_goal: semantic_scores[primary_goal]
        }),
        "method": "semantic",
        "semantic_scores": semantic_scores
    }


# ==================================================
# 7. HYBRID GOAL DETECTION
# ==================================================

def is_goal_explicitly_excluded(user_query, goal):
    """
    Detect whether a goal is explicitly excluded
    from the requested analysis.
    """

    query = re.sub(r"\s+", " ", user_query.lower()).strip()

    goal_terms = {
        "security": r"security|cybersecurity",
        "technical": r"technical|performance|architecture|engineering",
        "business": r"business|revenue|profitability|commercial",
        "user_experience": r"user experience|customer experience|usability|ux"
    }

    terms = goal_terms.get(goal, goal)

    exclusion_patterns = [
        rf"\b(?:do not|don't|avoid|skip|exclude|not required)\b"
        rf"[^.!?;]*\b(?:{terms})\b",

        rf"\b(?:{terms})\b[^.!?;]*"
        rf"\b(?:outside the scope|out of scope|not in scope|excluded)\b",

        rf"\b(?:outside the scope|out of scope|not in scope)\b"
        rf"[^.!?;]*\b(?:{terms})\b"
    ]

    return any(
        re.search(pattern, query)
        for pattern in exclusion_patterns
    )


def has_explicit_goal_objective(user_query, goal):
    """
    Check whether the query explicitly requests
    an analysis objective for the specified goal.
    """

    query = re.sub(r"\s+", " ", user_query.lower()).strip()

    if is_goal_explicitly_excluded(query, goal):
        return False

    objective_patterns = {

        "security": [
            r"\bsecurity audit\b",
            r"\banalyze security\b",
            r"\banalyse security\b",
            r"\bevaluate security\b",
            r"\bsecurity assessment\b",
            r"\bsecurity analysis\b",
            r"\binvestigate security\b",
            r"\bidentify security vulnerabilities\b",
            r"\bperform a security review\b",
            r"\bsecurity vulnerabilities\b",
            r"\bsecurity risks\b",
            r"\bsecurity researcher\b",
            r"\bsecurity expert\b"
        ],

        "technical": [
            r"\btechnical expert\b",
            r"\btechnical analyst\b",
            r"\bsoftware engineer\b",
            r"\btechnical analysis\b",
            r"\banalyze technical\b",
            r"\banalyse technical\b",
            r"\bevaluate technical\b",
            r"\btechnical assessment\b",
            r"\bevaluate system architecture\b",
            r"\banalyze system architecture\b",
            r"\banalyse system architecture\b",
            r"\bevaluate scalability\b",
            r"\banalyze scalability\b",
            r"\bevaluate api performance\b",
            r"\btechnical review\b",
            r"\bevaluate system performance\b",
            r"\btechnical perspective\b",
            r"\btechnical perspectives\b",
            r"\btechnical\s*,\s*business\b",
            "external service integration",
            "external service integrations",
            "third-party service integration",
            "third-party service integrations",
            "service integration reliability",
            "API integration reliability",
            "integrated services",
            "service dependencies",
            "external API reliability",
            "backend service integration"
        ],

        "business": [
            r"\bbusiness analyst\b",
            r"\bbusiness expert\b",
            r"\bbusiness analysis\b",
            r"\banalyze business\b",
            r"\banalyse business\b",
            r"\bevaluate business\b",
            r"\bbusiness assessment\b",
            r"\banalyze revenue\b",
            r"\banalyse revenue\b",
            r"\bevaluate profitability\b",
            r"\bbusiness opportunities\b",
            r"\bmarket analysis\b",
            r"\bbusiness review\b",
            r"\bevaluate business revenue\b",
            r"\brevenue opportunities\b",
            r"\bbusiness growth\b",
            r"\bbusiness perspective\b",
            r"\bbusiness perspectives\b",
            r"\bbusiness risks?\b",
            r"\bcustomer trust\b",
            r"\boperational risks?\b",
            r"\boperational impact\b",
            r"\boperational issues\b",
            r"\bcustomer complaints\b"
        ],

        "user_experience": [
            r"\buser experience analysis\b",
            r"\banalyze user experience\b",
            r"\banalyse user experience\b",
            r"\bevaluate user experience\b",
            r"\bux analysis\b",
            r"\bux assessment\b",
            r"\bevaluate usability\b",
            r"\banalyze usability\b",
            r"\banalyse usability\b",
            r"\bevaluate navigation\b",
            r"\binterface evaluation\b",
            r"\busability assessment\b",
            r"\bcustomer experience\b",
            r"\banalyze customer experience\b",
            r"\banalyse customer experience\b",
            r"\bwebsite usability\b",
            r"\bevaluate website usability\b",
            r"\buser[- ]experience perspective\b",
            r"\buser[- ]experience perspectives\b",
            r"\bnormal customer perspective\b",
            r"\bnormal customer\b",
            r"\bcustomer perspective\b",
            r"\bcustomer point of view\b",
            r"\bcustomer needs\b",
            r"\bcustomer concerns\b",
            r"\bcustomer satisfaction\b",
            r"\bcustomer trust\b",
            r"\beveryday user perspective\b",
            r"\banalyze from the customer's perspective\b",
            r"\banalyse from the customer's perspective\b",
            r"\banalyze from a customer perspective\b",
            r"\banalyse from a customer perspective\b"
        ]
    }

    patterns = objective_patterns.get(goal, [])

    return any(
        re.search(pattern, query)
        for pattern in patterns
    )


def detect_goals_hybrid(user_query):

    keyword_result = detect_goals_keyword(user_query)

    semantic_result = detect_goals_semantic(user_query)

    goals = list(GOAL_DESCRIPTIONS.keys())

    keyword_scores = dict(keyword_result["keyword_scores"])

    semantic_scores = semantic_result["semantic_scores"]

    specialized_goals = [
        "security",
        "business",
        "technical",
        "user_experience"
    ]

    # Remove explicitly excluded goals.
    excluded_goals = set()

    for goal in specialized_goals:

        if is_goal_explicitly_excluded(user_query, goal):

            excluded_goals.add(goal)

            keyword_scores[goal] = 0

    total_keywords = sum(keyword_scores.values())

    # --------------------------------------------------
    # 7.1 EXPLICIT GENERAL INTENT
    # --------------------------------------------------

    general_patterns = [
        # Summary and overview
        r"\bsummarize\b",
        r"\bsummary\b",
        r"\bsynopsis\b",
        r"\boverall\b",
        r"\bgeneral overview\b",
        r"\bneutral overview\b",
        r"\bobjective overview\b",
        r"\bbalanced overview\b",
        r"\bbrief overview\b",
        r"\bcompact overview\b",
        r"\bintroductory overview\b",

        # Main ideas and topics
        r"\bmain idea\b",
        r"\bcentral theme\b",
        r"\bmain subjects?\b",
        r"\bmajor subjects?\b",
        r"\bmain topics?\b",
        r"\bimportant points\b",
        r"\bkey information\b",
        r"\bkey points\b",
        r"\bmajor points\b",
        r"\bmain points\b",
        r"\btopics? (covered|included|discussed)\b",
        r"\bwhat should a new reader understand\b",
        r"\bwhat is this material generally about\b",

        # General content description
        r"\bprovided content\b",
        r"\bsupplied information\b",
        r"\bsupplied material\b",
        r"\bprovided material\b",
        r"\bprovided text\b",
        r"\bsupplied text\b",
        r"\bthis document\b",
        r"\bthis passage\b",
        r"\bthese notes\b",
        r"\bthese materials\b",
        r"\bcontent as a whole\b",
        r"\bwhat .* about overall\b",
        r"\bwhat .* discuss(es)?\b",
        r"\bwhat .* cover(s)?\b",

        # Neutral explanations
        r"\bplain[- ]language explanation\b",
        r"\bmain idea .* simple terms\b",
        r"\bwithout focusing on\b",
        r"\bwithout making recommendations\b",
        r"\bwithout outside assumptions\b",
        r"\bwithout judging\b",
        r"\bfactual description\b",
        r"\bneutral summary\b",
        r"\bquick introduction to the subject\b",
        r"\bsubject for someone unfamiliar\b",
        r"\bcentral message\b",

        # Broad and multi-perspective evaluation
        r"\bmultiple perspectives\b",
        r"\bfrom different perspectives\b",
        r"\bvarious perspectives\b",
        r"\bbalanced evaluation\b",
        r"\bbalanced assessment\b",
        r"\bcomplete assessment\b",
        r"\bbroad assessment\b",
        r"\bbroad understanding\b",
        r"\bhigh[- ]level evaluation\b",
        r"\bhigh[- ]level assessment\b",
        r"\bcomprehensive review\b",
        r"\ball major areas\b",
        r"\bdifferent dimensions\b",
        r"\bentire system\b",
        r"\bcomplete platform\b",
        r"\bwhole system\b",
        r"\bcontent from multiple angles\b"
    ]

    has_general_intent = any(
        re.search(pattern, user_query.lower())
        for pattern in general_patterns
    )

    # Explicit General intent takes priority only when
    # there are no specialized keyword matches.

    if has_general_intent and total_keywords == 0:

        return {
            "primary_goal": "general",
            "goal_weights": {"general": 1.0},
            "method": "hybrid",
            "keyword_scores": keyword_scores,
            "semantic_scores": semantic_scores,
            "hybrid_scores": {
                goal: 0.0 for goal in goals
            }
        }

    # --------------------------------------------------
    # 7.2 NORMALIZE KEYWORD SCORES
    # --------------------------------------------------

    if total_keywords > 0:

        keyword_weights = {
            goal: keyword_scores.get(goal, 0) / total_keywords
            for goal in goals
        }

    else:

        keyword_weights = {
            goal: 0.0 for goal in goals
        }

    # --------------------------------------------------
    # 7.3 SEMANTIC CONFIDENCE
    # --------------------------------------------------

    # Use the relative semantic ranking rather than
    # rejecting every score below a fixed threshold.

    specialized_goals = [
        "security",
        "business",
        "technical",
        "user_experience"
    ]

    highest_specialized = max(
        semantic_scores[goal]
        for goal in specialized_goals
    )

    highest_semantic = max(semantic_scores.values())

    semantic_confidence = {}

    for goal in goals:

        score = semantic_scores[goal]

        confidence = max(0.0, score)

        if goal in excluded_goals:
            confidence = 0.0

        semantic_confidence[goal] = confidence

    # --------------------------------------------------
    # 7.4 CALCULATE HYBRID SCORES
    # --------------------------------------------------

    hybrid_scores = {}

    for goal in goals:

        if goal == "general":

            hybrid_scores[goal] = (
                0.20 * semantic_confidence[goal]
            )

        else:

            hybrid_scores[goal] = (
                0.40 * keyword_weights[goal]
                + 0.60 * semantic_confidence[goal]
            )

    # --------------------------------------------------
    # 7.5 SELECT PRIMARY GOAL
    # --------------------------------------------------

    if total_keywords > 0:

        # Explicit domain vocabulary is strong evidence.
        # Semantic evidence helps resolve competing goals.

        specialized_scores = {
            goal: hybrid_scores[goal]
            for goal in specialized_goals
        }

        primary_goal = max(
            specialized_scores,
            key=specialized_scores.get
        )

        # If no keyword category is present, compare
        # General and specialized semantic scores.

    else:

        primary_goal = max(
            semantic_confidence,
            key=semantic_confidence.get
        )

        # General is selected when its semantic score
        # is higher than every specialized category.

    # --------------------------------------------------
    # 7.6 SELECT RELEVANT GOALS
    # --------------------------------------------------

    selected_goals = {}

    if primary_goal == "general":

        selected_goals = {
            "general": hybrid_scores["general"]
        }

    else:

        # Always retain the primary goal.
        selected_goals[primary_goal] = hybrid_scores[primary_goal]

        # Secondary agents require keyword evidence
        # and an explicit objective.
        for goal in specialized_goals:

            if goal == primary_goal:
                continue

            has_keyword = keyword_scores[goal] > 0

            has_explicit_objective = has_explicit_goal_objective(
                user_query,
                goal
            )

            if has_keyword and has_explicit_objective:

                selected_goals[goal] = hybrid_scores[goal]

    # --------------------------------------------------
    # 7.7 NORMALIZE FINAL WEIGHTS
    # --------------------------------------------------

    if not selected_goals or sum(selected_goals.values()) <= 0:

        selected_goals = {
            "general": 1.0
        }

        primary_goal = "general"

    weights = normalize_weights(selected_goals)

    return {
        "primary_goal": primary_goal,
        "goal_weights": weights,
        "method": "hybrid",
        "keyword_scores": keyword_scores,
        "semantic_scores": semantic_scores,
        "semantic_confidence": {
            goal: round(score, 4)
            for goal, score in semantic_confidence.items()
        },
        "hybrid_scores": {
            goal: round(score, 4)
            for goal, score in hybrid_scores.items()
        }
    }


# ==================================================
# 8. MAIN FUNCTION
# ==================================================

def detect_goals(user_query):

    return detect_goals_hybrid(user_query)

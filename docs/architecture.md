# System Architecture

## Multi-Agent Adaptive Intelligence System for Observer Goal Modeling

### 1. Architecture Overview

The system analyzes application content according to the goals and perspectives of the observer. It uses hybrid goal detection to identify relevant objectives and coordinates specialized agents to generate an observer-centric report.

### 2. System Architecture Diagram

```mermaid
flowchart TD
    A["Observer / User"] --> B["React Frontend"]
    B --> C["Application Content + Observer Query"]
    C --> D["FastAPI Backend - main.py"]
    D --> E["POST /observer-report"]
    E --> F["Input Validation"]
    F --> G["Adaptive Analysis - orchestrator.py"]

    G --> H["Hybrid Goal Detection - goal_model.py"]

    H --> I["Keyword-Based Detection"]
    H --> J["Semantic-Based Detection"]

    I --> K["Keyword Scores"]
    J --> L["Sentence Transformer<br/>all-MiniLM-L6-v2"]
    L --> M["Semantic Similarity Scores"]

    K --> N["Hybrid Score Calculation"]
    M --> N

    N --> O["Primary Goal and Goal Weights"]
    O --> P["Secondary Goal Selection"]
    P --> Q["Agent Selection"]

    Q --> R{"Primary Goal is General?"}
    R -->|Yes| S["Select All Four Agents"]
    R -->|No| T["Select Relevant Agents"]

    S --> U["Sequential Agent Execution"]
    T --> U

    U --> V["Security Agent"]
    V --> W["Business Agent"]
    W --> X["Technical Agent"]
    X --> Y["UX Agent"]

    V -.-> Z["Individual Error Handling"]
    W -.-> Z
    X -.-> Z
    Y -.-> Z

    U --> AA["Analysis Results"]
    Z --> AA

    AA --> AB["Generate Observer Report"]
    AB --> AC["Collect Findings"]
    AC --> AD["Classify Goal Importance"]
    AD --> AE["Group Identical Observations"]
    AE --> AF["Observer-Centric JSON Report"]

    AF --> AG["FastAPI Response"]
    AG --> B

    B --> AH["Display Findings and Priorities"]
    B --> AI["Compare Observer Perspectives"]
    B --> AJ["Export Comparison PDF"]
```

### 3. Major Components

| Component | Source File | Responsibility |
|---|---|---|
| Frontend | frontend/src/App.jsx | Collects input and displays analysis |
| API Backend | backend/main.py | Handles API requests and validation |
| Goal Detection | backend/goal_model.py | Identifies observer goals |
| Content Processing | backend/content_processor.py | Splits content into smaller chunks |
| Orchestrator | backend/orchestrator.py | Selects and coordinates agents |
| Security Agent | backend/agents.py | Performs security analysis |
| Business Agent | backend/business_agent.py | Performs business analysis |
| Technical Agent | backend/technical_agent.py | Performs technical analysis |
| UX Agent | backend/ux_agent.py | Performs user experience analysis |

### 4. Hybrid Goal Detection

The goal detection module combines keyword-based matching and semantic similarity.

**Keyword detection:**
- Identifies goal-related terms in the observer query.
- Calculates keyword scores for different goal categories.

**Semantic detection:**
- Uses Sentence Transformers.
- Model: `sentence-transformers/all-MiniLM-L6-v2`.
- Calculates semantic similarity between the observer query and predefined goal descriptions.

**Hybrid scoring:**

For specialized goals:

H(g) = 0.40 K(g) + 0.60 S(g)

Where:
- K(g) represents normalized keyword scores.
- S(g) represents semantic confidence.
- H(g) represents the hybrid score.

The general goal uses a separate semantic scoring calculation.

The system identifies a primary goal and selects eligible secondary goals using keyword evidence and explicit objective matching.

### 5. Multi-Agent Orchestration

The orchestrator coordinates four specialized agents:

1. Security Agent
2. Business Agent
3. Technical Agent
4. User Experience Agent

Agent selection depends on the detected observer goals.

When the primary goal is general, all four agents are selected.

The agents execute sequentially. Individual exception handling allows the remaining agents to continue if one agent fails.

### 6. Observer Report Generation

The report generation module:

1. Collects findings from successful agents.
2. Calculates goal importance.
3. Records agent contributions and selection reasons.
4. Groups findings with identical normalized observations.
5. Preserves individual perspectives.
6. Generates a structured JSON response.

### 7. Supporting Content Processing

The application also provides a separate content-processing endpoint:

`POST /process-content`

The content processor:
- Accepts source content.
- Splits the content into words.
- Creates chunks of 500 words by default.
- Returns the resulting chunks.

This is a separate API capability and is not currently part of the main `/observer-report` execution pipeline.

### 8. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Frontend Build Tool | Vite |
| Backend | Python |
| API Framework | FastAPI |
| Data Validation | Pydantic |
| Goal Detection | Hybrid Keyword and Semantic Approach |
| Semantic Model | Sentence Transformers |
| Semantic Encoder | all-MiniLM-L6-v2 |
| API Communication | REST API |
| Report Export | PDF |

### 9. Main API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API status |
| GET | `/health` | Health check |
| POST | `/detect-goal` | Detect observer goals |
| POST | `/process-content` | Process and chunk content |
| POST | `/analyze-security` | Security analysis |
| POST | `/analyze-business` | Business analysis |
| POST | `/analyze-technical` | Technical analysis |
| POST | `/analyze-ux` | UX analysis |
| POST | `/adaptive-analysis` | Adaptive multi-agent analysis |
| POST | `/observer-report` | Generate unified observer report |

### 10. Key Architectural Characteristics

- Observer-centric analysis.
- Hybrid keyword and semantic goal detection.
- Goal-weight-based agent selection.
- Four specialized analysis agents.
- Sequential agent execution.
- Individual agent failure handling.
- Finding aggregation and observation grouping.
- Observer-specific report generation.
- Comparison of different observer perspectives.


# Multi-Agent Adaptive Intelligence System for Observer Goal Modeling

## 1. Project Overview

The Multi-Agent Adaptive Intelligence System for Observer Goal Modeling is an observer-centric intelligent analysis framework that analyzes the same information from different perspectives based on the goals and intentions of the observer.

The system identifies the observer's goal, calculates goal importance weights, and dynamically selects specialized analytical agents to generate perspective-specific findings.

For example, the same banking application can be analyzed from the perspectives of a security researcher, business analyst, technical expert, or normal customer.

## 2. Key Features

- Observer goal detection and adaptive goal weighting.
- Dynamic selection of specialist agents.
- Four specialized analytical agents.
- Observer-specific findings and recommendations.
- Finding aggregation and grouping.
- Comparison of two observer perspectives.
- Interactive React dashboard.
- PDF report generation.
- REST API integration.
- Input validation and error handling.

## 3. Specialist Agents

| Agent | Responsibility |
|---|---|
| Security Analysis Agent | Authentication, session management, encryption and data protection |
| Business Analysis Agent | Revenue, profitability, customer acquisition and retention |
| Technical Analysis Agent | Architecture, REST APIs, databases and technical performance |
| UX Analysis Agent | Account access, transaction experience and customer notifications |

## 4. Technology Stack

### Backend
- Python
- FastAPI
- Pydantic
- Uvicorn
- NumPy
- Scikit-learn
- Sentence Transformers

### Frontend
- React
- React DOM
- Vite
- JavaScript
- ESLint

## 5. Project Structure

```text
observer-goal-ai/
├── backend/
│   ├── main.py
│   ├── agents.py
│   ├── business_agent.py
│   ├── technical_agent.py
│   ├── ux_agent.py
│   ├── goal_model.py
│   ├── orchestrator.py
│   ├── content_processor.py
│   ├── requirements.txt
│   └── evaluation/
├── frontend/
│   ├── public/
│   ├── src/
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── README.md
└── .gitignore
```

## 6. Prerequisites

- Python
- Node.js and npm
- Git (optional)
- Visual Studio Code (recommended)

## 7. Installation and Setup

### Backend Setup

Navigate to the backend directory:

```powershell
cd backend
```

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install backend dependencies:

```powershell
pip install -r requirements.txt
```

Start the backend server:

```powershell
python -m uvicorn main:app --reload
```

Backend URL: http://127.0.0.1:8000

Swagger API documentation: http://127.0.0.1:8000/docs

### Frontend Setup

Open a second terminal and navigate to the frontend directory:

```powershell
cd frontend
```

Install frontend dependencies:

```powershell
npm ci
```

Start the frontend development server:

```powershell
npm run dev
```

Frontend URL: http://localhost:5173/

## 8. Running the Complete Application

Keep both backend and frontend terminals running.

Backend:

```powershell
cd backend
.\.venv\Scripts\Activate.ps1
python -m uvicorn main:app --reload
```

Frontend:

```powershell
cd frontend
npm run dev
```

Open http://localhost:5173/ in your browser.

## 9. API Documentation

### Observer Report API

Endpoint: POST /observer-report

Sample request:

```json
{
  "content": "The banking application uses password authentication and OTP verification. However, session tokens remain active after logout and sensitive information is transmitted without encryption.",
  "user_query": "Analyze this application from the perspective of a security researcher."
}
```

The response includes the detected primary goal, goal weights, selected agents, findings, priorities, grouped observations and execution summary.

## 10. Observer Comparison

The comparison feature allows two observers to analyze the same application content from different perspectives.

Example:
- Observer A: Security Researcher
- Observer B: Normal Customer (User Experience)

The system displays shared and observer-specific observations.

Shared observations currently use normalized exact-text matching rather than semantic similarity.

## 11. PDF Report Generation

The frontend supports PDF export for observer comparison reports, including observer details, selected agents, findings, shared observations and comparison summaries.

## 12. Testing

Run the backend test suite using:

```powershell
python -m pytest
```

The API can also be tested using Swagger at:

http://127.0.0.1:8000/docs

## 13. Limitations

- Shared observations use normalized exact-text matching rather than semantic similarity.
- Agent findings and priority levels are preliminary and require human review.
- Analysis quality depends on input content and detected observer goals.

## 14. Future Enhancements

- Semantic similarity-based observation matching.
- Improved adaptive goal detection.
- Additional specialist agents.
- Advanced evaluation and benchmarking.
- Improved explainability and recommendation quality.

## 15. Conclusion

The Multi-Agent Adaptive Intelligence System for Observer Goal Modeling demonstrates an adaptive approach to information analysis in which the same input can produce different analytical findings depending on the observer's goals.

By combining observer goal detection, adaptive orchestration and specialized agents, the framework provides a structured approach to observer-centric analysis.

## 16. Project Verification Results

### Backend Verification
- Dependencies installed successfully using requirements.txt.
- Python syntax compilation completed successfully.
- All 5 automated tests passed.
- Four-agent integration test passed.
- API input validation tested successfully.

### Frontend Verification
- Frontend dependencies installed successfully using npm ci.
- npm security audit reported zero vulnerabilities.
- Production build completed successfully using npm run build.

### 17. Running the Application

Run the backend and frontend in separate terminals.

Backend:
1. Open PowerShell and navigate to the project folder.
2. Run:
   cd backend
   .\.venv\Scripts\Activate.ps1
   python -m uvicorn main:app --reload

Frontend:
1. Open another PowerShell terminal.
2. Navigate to the project folder.
3. Run:
   cd frontend
   npm run dev

Application URLs:
- Frontend: http://localhost:5173/
- Backend: http://127.0.0.1:8000/
- API Documentation: http://127.0.0.1:8000/docs


## System Architecture

The complete system architecture, including the hybrid goal detection workflow, multi-agent orchestration, specialized agents, and report generation, is documented here:

[View System Architecture](docs/architecture.md)




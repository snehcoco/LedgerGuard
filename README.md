# LedgerGuard
### Agentic AI-Based Financial Transaction Fraud Detection & Investigation System

LedgerGuard is an AI-assisted financial transaction monitoring and fraud investigation platform built using Python, LangChain, RAG (Retrieval-Augmented Generation), and Agentic AI. It analyses financial transactions using predefined rules and conditions to identify potentially suspicious activities, assign risk levels, and generate detailed investigation reports.

Unlike conventional rule-based fraud detection applications that simply flag suspicious transactions, LedgerGuard integrates a RAG-based knowledge retrieval system and specialised AI agents to investigate flagged transactions, retrieve relevant financial fraud guidelines, and provide contextual explanations for identified anomalies.

The application combines deterministic transaction analysis with intelligent document retrieval and multi-agent orchestration to provide transparent, explainable, and context-aware fraud investigation.

---

## Key Features

### 1. Transaction Monitoring
- Enter transaction details manually through an interactive interface.
- Upload transaction records using CSV files.
- Monitor transaction amount, timestamp, location, transaction type, and account balance.
- Maintain transaction history for investigation and analysis.
- Analyse transactions when they are submitted.

### 2. Rule-Based Fraud Detection

LedgerGuard uses predefined conditions and configurable thresholds to identify suspicious transactions without relying on machine learning models.

The detection engine evaluates transactions using multiple criteria:

- **High-Value Transactions:** Identifies transactions exceeding a predefined amount threshold.
- **Unusual Transaction Timing:** Flags transactions conducted during unusual hours, such as midnight to 4 AM.
- **Low Remaining Balance:** Identifies transactions that leave an account balance below the configured minimum threshold.
- **Unusual Transaction Location:** Flags transactions occurring outside configured or previously recorded locations, when location history is available.
- **Multiple Transactions:** Identifies repeated transactions within a configurable time interval.
- **Unusual Transaction Patterns:** Detects combinations of suspicious transaction characteristics using predefined rules.

Each triggered condition contributes to a configurable risk score.

### 3. Transaction Risk Assessment

Every transaction receives a risk score based on the number and severity of suspicious conditions identified.

Transactions are categorised into:

| Risk Level | Description |
|---|---|
| Low Risk | No significant suspicious indicators identified. |
| Medium Risk | One or more potentially suspicious indicators detected. |
| High Risk | Multiple significant suspicious indicators detected. |

The system provides the specific rules triggered during the assessment instead of displaying only a fraud or legitimate classification.

### 4. RAG-Based Fraud Knowledge Assistant

LedgerGuard integrates Retrieval-Augmented Generation (RAG) to provide contextual information and explanations based on an external knowledge base.

Users can upload financial security documents, fraud prevention guidelines, banking policies, and transaction monitoring documentation.

**RAG Pipeline:**

1. Upload PDF or text documents.
2. Extract document content using LangChain document loaders.
3. Divide documents into smaller chunks using text splitters.
4. Generate vector embeddings using an embedding model.
5. Store embeddings in a vector database.
6. Retrieve relevant document sections based on user queries.
7. Pass retrieved information to the LLM to generate context-aware responses.

**Knowledge Assistant Capabilities:**
- Ask questions about financial fraud prevention.
- Retrieve relevant fraud indicators from uploaded documents.
- Understand common transaction fraud patterns.
- Explain financial security guidelines.
- Provide supporting references for investigation findings.
- Answer questions about previously uploaded documentation.

### 5. Agentic AI-Based Fraud Investigation

LedgerGuard uses specialised AI agents coordinated through LangGraph to perform different stages of transaction investigation.

**Transaction Analysis Agent**
- Receives transaction details and rule-based detection results.
- Examines triggered suspicious conditions.
- Organises transaction-related evidence.
- Identifies areas requiring further investigation.

**Fraud Research Agent**
- Retrieves relevant information from the RAG knowledge base.
- Searches uploaded fraud prevention guidelines and documentation.
- Identifies relevant fraud indicators.
- Provides supporting document references.

**Fraud Investigation Agent**
- Combines transaction analysis results with retrieved knowledge.
- Examines the relationship between multiple suspicious indicators.
- Generates contextual explanations.
- Prepares a structured investigation report.

**Decision and Alert Agent**
- Reviews the investigation output.
- Assigns an investigation priority based on the deterministic risk assessment.
- Recommends appropriate verification actions.
- Generates alerts for transactions requiring attention.
- Escalates high-risk cases for manual review.

Agents assist with investigation and recommendations. Actual transaction approval, rejection, or account restrictions remain subject to deterministic application rules and authorised human decisions.

### 6. AI-Generated Investigation Reports

For every flagged transaction, LedgerGuard generates a structured investigation report containing:

- Transaction identification details.
- Transaction risk score and risk category.
- Suspicious conditions detected.
- Explanation of each triggered rule.
- Relevant information retrieved from the knowledge base.
- AI-generated investigation summary.
- Recommended verification steps.
- Investigation status.

### 7. Fraud Monitoring Dashboard

An interactive dashboard provides an overview of transaction activity.

**Dashboard Metrics:**
- Total transactions analysed.
- Transactions flagged as suspicious.
- Low, medium, and high-risk transactions.
- Transactions awaiting investigation.
- Completed investigations.
- Transaction activity over time.

**Additional Dashboard Features:**
- Submit single transactions or upload a CSV batch from the Submit Transactions tab.
- View the latest CSV batch results and investigation details without leaving that tab.
- Search transactions using transaction IDs.
- Filter transactions by risk level.
- View individual transaction investigation reports.
- Monitor suspicious transaction trends.
- Review previous investigation records.

### 8. Human-in-the-Loop Investigation

LedgerGuard supports human oversight during fraud investigation.

- High-risk transactions can be sent for manual verification.
- Administrators can review AI-generated investigation reports.
- Mark investigations as reviewed from the dashboard.
- Final decisions can be recorded.
- Investigation history can be maintained for auditing.

---

## System Architecture

LedgerGuard follows a modular architecture that separates transaction analysis, knowledge retrieval, AI investigation, and application management.

### Overall Workflow

```text
                  USER
                    |
                    v
            STREAMLIT DASHBOARD
                    |
                    v
             FASTAPI BACKEND
                    |
                    v
          TRANSACTION PROCESSING
                    |
                    v
          RULE-BASED DETECTION
                    |
                    v
           RISK ASSESSMENT ENGINE
                    |
                    v
           LANGGRAPH WORKFLOW
                    |
        +-----------+-----------+
        |           |           |
        v           v           v
   Transaction    Fraud      Investigation
    Analysis     Research       Agent
     Agent        Agent
                    |
                    v
              RAG PIPELINE
                    |
          +---------+---------+
          |                   |
          v                   v
     DOCUMENTS           VECTOR DATABASE
          |                   |
          +---------+---------+
                    |
                    v
          INVESTIGATION REPORT
                    |
                    v
             DECISION AGENT
                    |
                    v
           ALERTS AND REPORTS
                    |
                    v
             DASHBOARD
```

### RAG Architecture

```text
       PDF / TXT DOCUMENTS
                |
                v
       DOCUMENT LOADERS
                |
                v
         TEXT EXTRACTION
                |
                v
          TEXT SPLITTING
                |
                v
       EMBEDDING GENERATION
                |
                v
         VECTOR DATABASE
                |
                v
          USER QUESTION
                |
                v
        SIMILARITY SEARCH
                |
                v
        RETRIEVED CONTEXT
                |
                v
              LLM
                |
                v
       CONTEXTUAL RESPONSE
```

---

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Application Framework | LangChain |
| Agent Orchestration | LangGraph |
| Large Language Model | Groq API / Gemini API |
| Embedding Model | Hugging Face Sentence Transformers |
| Vector Database | FAISS / ChromaDB |
| Document Processing | PyPDF, LangChain Document Loaders |
| Backend | FastAPI |
| Frontend | Streamlit |
| Database | SQLite / PostgreSQL |
| Data Processing | Pandas |
| Visualisation | Plotly |
| API Testing | Postman |
| Version Control | Git and GitHub |

**Note:** The project does not use machine learning for transaction fraud classification. Embedding models are used exclusively for semantic document retrieval within the RAG pipeline.

---

## Project Structure

```text
LedgerGuard/
│
├── app/
│   ├── main.py
│   │
│   ├── frontend/
│   │   ├── dashboard.py
│   │   ├── transaction_form.py
│   │   ├── investigation.py
│   │   └── knowledge_assistant.py
│   │
│   ├── backend/
│   │   ├── api.py
│   │   ├── routes/
│   │   │   ├── transactions.py
│   │   │   ├── investigations.py
│   │   │   └── knowledge_base.py
│   │   │
│   │   └── services/
│   │       ├── transaction_service.py
│   │       ├── fraud_detection.py
│   │       ├── risk_assessment.py
│   │       └── alert_service.py
│   │
│   ├── agents/
│   │   ├── transaction_agent.py
│   │   ├── research_agent.py
│   │   ├── investigation_agent.py
│   │   ├── decision_agent.py
│   │   └── workflow.py
│   │
│   ├── rag/
│   │   ├── document_loader.py
│   │   ├── text_splitter.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── qa_chain.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   ├── models.py
│   │   └── repository.py
│   │
│   └── utils/
│       ├── config.py
│       └── helpers.py
│
├── data/
│   ├── sample_transactions.csv
│   └── knowledge_base/
│
├── vector_store/
│
├── tests/
│   ├── test_fraud_detection.py
│   ├── test_risk_assessment.py
│   ├── test_rag.py
│   └── test_agents.py
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
└── run.py
```

---

## Transaction Detection Logic

LedgerGuard uses a configurable rule-based detection engine.

### Example Detection Rules

| Rule | Condition | Result |
|---|---|---|
| High Transaction Amount | Amount exceeds configured threshold | Suspicious |
| Unusual Transaction Time | Transaction occurs between 12 AM and 4 AM | Suspicious |
| Low Remaining Balance | Remaining balance falls below minimum limit | Suspicious |
| Unusual Location | Location differs from configured location history | Requires review |
| Frequent Transactions | Multiple transactions occur within a defined interval | Suspicious |

### Example Risk Scoring

The application assigns configurable weights to different suspicious conditions.

An illustrative scoring formula:

```text
Risk Score = Amount Risk Score + Time Risk Score + Balance Risk Score + Location Risk Score + Frequency Risk Score
```

Each rule contributes points when its condition is satisfied.

The final score is capped at 100.

Example risk categorisation:

```python
if risk_score >= 70:
    risk_level = "High"
elif risk_score >= 35:
    risk_level = "Medium"
else:
    risk_level = "Low"
```

The weights and thresholds can be adjusted through application configuration.

The score represents a rule-based risk assessment, not a statistically calibrated probability of fraud.

---

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/LedgerGuard.git

cd LedgerGuard
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
LLM_MODEL=your_supported_model_name
DATABASE_URL=sqlite:///./ledgerguard.db
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
VECTOR_STORE_PATH=./vector_store
```

Use the appropriate API key and supported model configuration for your chosen LLM provider.

### 5. Run the Backend

```bash
uvicorn app.backend.api:app --reload
```

The FastAPI application will be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Run the Frontend

```bash
python -m streamlit run app/frontend/dashboard.py
```

The LedgerGuard dashboard will be available at:

```text
http://localhost:8501
```

---

## Application Modules

### Transaction Management

Users can submit transactions containing:

- Transaction ID
- Account ID
- Transaction amount
- Transaction location
- Transaction timestamp
- Transaction type
- Available account balance

The system processes the information and passes it to the rule-based fraud detection engine.

### Knowledge Base Management

Administrators can upload and manage documents related to financial fraud detection and prevention.

The documents are processed and indexed in the vector database for semantic retrieval.

### Investigation Management

Flagged transactions are passed through the agentic investigation workflow.

The investigation agents retrieve relevant information, analyse suspicious indicators, and prepare structured reports.

### Alert Management

The system maintains alerts for suspicious transactions and allows administrators to review and update their investigation status.

---

## Future Enhancements

- Integration with external banking transaction APIs.
- Support for additional fraud detection rules.
- Multi-account transaction monitoring.
- Advanced transaction relationship analysis.
- Transaction network visualisation.
- Automated investigation report generation in PDF format.
- Role-based access control for users and administrators.
- Email notifications for high-risk transactions.
- Improved agent coordination and investigation memory.
- Audit logs for investigation decisions.
- Support for additional document formats.

---

## Limitations

- The current detection mechanism relies on predefined rules and configured thresholds.
- Rule-based detection cannot identify every previously unknown fraud pattern.
- The RAG system provides information based on the uploaded knowledge base and does not independently verify the authenticity of external financial policies.
- LLM-generated explanations may contain inaccuracies and should be reviewed.
- Historical transaction comparisons require sufficient and reliable account transaction history.
- The application is an educational and prototype-level fraud monitoring system, not a replacement for production banking fraud prevention infrastructure.

---

## Project Objective

The primary objective of LedgerGuard is to demonstrate how traditional rule-based transaction monitoring can be enhanced through Retrieval-Augmented Generation and Agentic AI.

By combining deterministic fraud detection, semantic document retrieval, and coordinated AI agents, the application aims to provide a more transparent, informative, and explainable approach to financial transaction monitoring and fraud investigation.

---

## License

This project is developed for educational and research purposes. It is under the MIT License.

# Enterprise ITSM AI Platform
### AI-Powered Enterprise IT Service Management and Incident Intelligence Platform

An intelligent IT Service Management (ITSM) application that combines Machine Learning, Large Language Models (LLMs), and Retrieval-Augmented Generation (RAG) to streamline IT support operations.

## 🚀 Live Demo

**Application:** https://enterprise-itsm-ai-mnmcp3fdrg6d5jrywz8mhl.streamlit.app/

**GitHub Repository:** https://github.com/Hepsibah2004/Enterprise-ITSM-AI

## 📌 Project Overview

The Enterprise ITSM AI Platform is designed to help IT support teams manage employee incidents, classify support tickets, predict incident priorities, monitor Service Level Agreements (SLAs), and provide AI-powered troubleshooting assistance.

The application integrates traditional IT service management workflows with machine learning models and a Groq-powered LLM knowledge assistant.

## ✨ Key Features

### 1. IT Ticket Management
- Create and manage IT support tickets.
- Track ticket status and resolution.
- Assign tickets to appropriate support teams.
- Update ticket priority.

### 2. Machine Learning-Based Classification
- Automatically categorizes IT incidents.
- Identifies Network, Hardware, Software, and Access Management issues.
- Uses TF-IDF and Logistic Regression.

### 3. AI-Based Priority Prediction
- Predicts incident priority.
- Classifies incidents into Critical, High, Medium, and Low.
- Displays prediction confidence.

### 4. AI Knowledge Assistant
- Answers IT support questions using an LLM.
- Integrates Groq API.
- Provides troubleshooting guidance.
- Uses internal knowledge-base documents.

### 5. Retrieval-Augmented Generation (RAG)
- Retrieves relevant IT support documents.
- Uses TF-IDF and cosine similarity for document retrieval.
- Provides contextual answers using the retrieved information.
- Displays knowledge sources.

### 6. SLA Monitoring
- Tracks ticket resolution deadlines.
- Monitors SLA status.
- Uses priority-based SLA targets.

### 7. Reports and Analytics
- Ticket statistics.
- Incident priority distribution.
- Category analysis.
- Interactive visualizations.
- CSV report export.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application |
| SQLite | Database |
| Scikit-learn | Machine Learning |
| TF-IDF | Text feature extraction and document retrieval |
| Logistic Regression | Incident classification and priority prediction |
| Groq API | LLM integration |
| Pandas | Data processing |
| Plotly | Interactive charts |
| GitHub | Version control |
| Streamlit Community Cloud | Deployment |

## 🏗️ Project Structure

```text
Enterprise-ITSM-AI/
│
├── knowledge_base/
│   ├── hardware_support.txt
│   ├── network_support.txt
│   └── software_support.txt
│
├── modules/
│   ├── ai/
│   │   ├── priority_prediction.py
│   │   └── rag_assistant.py
│   │
│   ├── database/
│   │   └── db_manager.py
│   │
│   ├── app.py
│   ├── classification.py
│   └── ticket_management.py
│
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Groq API key

### 1. Clone the Repository

```bash
git clone https://github.com/Hepsibah2004/Enterprise-ITSM-AI.git
```

### 2. Navigate to the Project

```bash
cd Enterprise-ITSM-AI
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Groq API Key

Create a Groq API key through the Groq Console.

For local development, configure the key using Streamlit secrets.

Create:

`.streamlit/secrets.toml`

Add:

```toml
GROQ_API_KEY = "your_actual_groq_api_key"
```

Never upload API keys or secrets to GitHub.

### 5. Run the Application

```bash
streamlit run modules/app.py
```

## 🧠 Machine Learning Approach

The application uses Scikit-learn pipelines with:

- TF-IDF Vectorization
- Logistic Regression
- Text classification
- Probability-based prediction confidence

The models use a small synthetic training dataset created for demonstration purposes.

## 🤖 RAG Architecture

The Knowledge Assistant follows this workflow:

1. Employee submits a question.
2. Application loads IT knowledge-base documents.
3. TF-IDF converts document content and the question into numerical representations.
4. Cosine similarity identifies the most relevant document.
5. Retrieved content is passed to the Groq LLM.
6. The LLM generates a contextual response.
7. The application displays the answer and source document.

## 🔐 Security Considerations

- API keys are stored in Streamlit Secrets.
- Credentials should never be committed to GitHub.
- The application is an educational demonstration and does not implement a complete enterprise authentication or authorization system.

## ⚠️ Limitations

- Machine learning models use small synthetic datasets.
- Prediction confidence is not equivalent to model accuracy.
- Knowledge retrieval uses basic TF-IDF and cosine similarity.
- SLA calculations use simplified elapsed-time deadlines.
- SQLite storage on Streamlit Community Cloud is not guaranteed to persist across restarts or redeployments.
- The application does not connect to a real enterprise ticketing system.

## 🔮 Future Enhancements

- Expand training datasets with real, anonymized IT incident records.
- Implement advanced semantic search using vector embeddings.
- Introduce role-based access control and authentication.
- Integrate persistent cloud database storage.
- Add automated incident notifications.
- Implement advanced SLA escalation workflows.
- Integrate with enterprise ITSM platforms.

## 🎯 Project Objectives

- Apply Machine Learning to IT incident classification.
- Integrate LLMs into enterprise IT support workflows.
- Implement a basic RAG-based knowledge assistant.
- Demonstrate database management and ticket lifecycle operations.
- Build an interactive IT operations analytics dashboard.

## 📌 Project Status

Core application features implemented and deployed. Functional testing and further improvements are ongoing.

## 👩‍💻 Author

**Hepsibah**

B.Tech – Artificial Intelligence and Data Science  
Loyola Institute of Technology

---

*This project is developed as an educational and professional portfolio demonstration of AI-powered IT Service Management.*

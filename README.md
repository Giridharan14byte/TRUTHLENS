# TRUTHLENS
### Explainable AI for Online Content Credibility Analysis

**Verify Information. Examine Evidence. Understand AI Decisions.**

TruthLens is an Explainable AI-powered platform designed to analyze the credibility of online information using transformer-based classification, evidence retrieval, semantic similarity, LLM-powered reasoning, and SHAP explainability.

Unlike conventional classification systems that provide only a prediction, TruthLens aims to make AI-assisted verification more transparent by presenting classification results, relevant evidence, contextual reasoning, and influential features behind model predictions.

The platform integrates Natural Language Processing, Large Language Models, and Explainable AI into a unified content credibility analysis workflow.

---

## 1. Project Overview

Online information spreads rapidly, making it increasingly difficult to distinguish reliable claims from misleading or unverified content.

TruthLens explores a multi-stage AI approach to content credibility analysis by combining machine learning predictions with external evidence and explainability techniques.

### Core Capabilities

- **Claim Classification:** Analyze submitted claims using RoBERTa.
- **Evidence Retrieval:** Retrieve relevant external information for contextual analysis.
- **Semantic Analysis:** Compare claims and retrieved evidence using sentence embeddings.
- **LLM Reasoning:** Use Mistral to analyze selected evidence and generate contextual explanations.
- **Verdict Fusion:** Combine classification and evidence-analysis outputs through custom decision logic.
- **Explainable AI:** Apply SHAP to investigate influential input features.
- **Verification History:** Store and retrieve analysis results using MongoDB.

## 2. Key Features

| Feature | Description |
|---|---|
| AI Classification | Transformer-based claim classification using RoBERTa. |
| Evidence Retrieval | Retrieves relevant external information. |
| Semantic Similarity | Measures contextual similarity between claims and evidence. |
| LLM Integration | Mistral-powered evidence analysis through Ollama. |
| Verdict Generation | Combines model predictions and evidence analysis. |
| SHAP Explainability | Identifies influential features behind classifier predictions. |
| History Management | Stores previous verification results in MongoDB. |
| Full-Stack Application | React frontend integrated with FastAPI backend. |

## 3. System Architecture

TruthLens follows a modular architecture that separates frontend interaction, backend orchestration, AI inference, evidence analysis, explainability, and data persistence.

```mermaid
flowchart TD
    U[User] --> UI[React Frontend]
    UI --> API[FastAPI Backend]
    API --> P[Claim Preprocessing]

    P --> R[RoBERTa Classifier]
    P --> E[Evidence Retrieval]

    E --> S[Sentence Embeddings]
    S --> SIM[Semantic Similarity]
    SIM --> L[Mistral via Ollama]

    R --> F[Verdict Fusion]
    L --> F

    R --> X[SHAP Explainability]

    F --> O[Verification Result]
    X --> O

    O --> API
    API --> DB[(MongoDB)]
    API --> UI
```

### Architecture Components

| Component | Responsibility |
|---|---|
| React | User interface |
| FastAPI | Backend API and orchestration |
| Python | AI processing |
| RoBERTa | Claim classification |
| Evidence Retrieval | External information retrieval |
| Sentence Embeddings | Semantic representation |
| Mistral | Contextual evidence reasoning |
| Ollama | Local LLM execution |
| Verdict Fusion | Combines analysis outputs |
| SHAP | Model explainability |
| MongoDB | Result persistence |

## 4. AI Verification Pipeline

The verification workflow consists of the following processing stages.

| Stage | Processing | Technology |
|---|---|---|
| 01 | Claim preprocessing | Python |
| 02 | Claim classification | RoBERTa |
| 03 | Evidence retrieval | External information sources |
| 04 | Semantic representation | Sentence Embeddings |
| 05 | Claim-evidence comparison | Semantic Similarity |
| 06 | Evidence reasoning | Mistral + Ollama |
| 07 | Final assessment | Custom Decision Logic |
| 08 | Feature attribution | SHAP |
| 09 | Result persistence | MongoDB |

### Classification

RoBERTa analyzes the submitted claim using contextual language representations and generates an initial prediction with associated confidence information.

### Evidence Retrieval and Semantic Analysis

Relevant external information is retrieved and transformed into semantic representations.

Sentence embeddings help identify relevant contextual relationships between the submitted claim and retrieved evidence.

### LLM-Based Reasoning

Mistral, running locally through Ollama, processes selected evidence to generate a contextual reasoning output.

### Verdict Fusion

The initial classification and evidence-analysis outputs are combined through custom decision logic to produce the final assessment.

### Explainability

SHAP investigates feature contributions associated with the classifier's prediction, helping users understand which input features influenced the model output.

## 5. Explainable AI

A major objective of TruthLens is to make AI-assisted credibility analysis more interpretable.

SHAP (SHapley Additive exPlanations) is based on Shapley values from cooperative game theory. It estimates the contribution of individual features to a model's prediction relative to a reference output.

In TruthLens, SHAP-based analysis helps investigate:

- Influential words and tokens.
- Feature contributions to predictions.
- Model classification behavior.
- Factors influencing the classifier's output.

**Note:** SHAP explains model behavior; it does not independently establish the factual truth of a claim.

## 6. Application Screenshots

The following screenshots illustrate the primary application modules.

### Login page

![TruthLens Login page](assets/screenshots/login.png)

### Dashboard

![TruthLens Dashboard](assets/screenshots/dashboard.png)

### Claim Submission

![Claim Input](assets/screenshots/claim-input.png)

### AI Classification and Final Verdict

![Final Verdict](assets/screenshots/verdict.png)

### Verdict Summary

![Summary](assets/screenshots/summary.png)

### Retrieved Evidence

![Evidence Analysis](assets/screenshots/evidence.png)

### SHAP Explainability

![SHAP Explainability](assets/screenshots/explainability.png)

### Verification History

![Verification History](assets/screenshots/history.png)

### Profile page

![Profile](assets/screenshots/profile.png)

## 7. Technology Stack

| Category | Technologies |
|---|---|
| Frontend | React, JavaScript, HTML, CSS |
| Backend | Python, FastAPI |
| NLP | RoBERTa, Hugging Face Transformers |
| Semantic Analysis | Sentence Embeddings |
| Explainable AI | SHAP |
| Large Language Model | Mistral |
| Local LLM Runtime | Ollama |
| Database | MongoDB |
| Communication | REST APIs |

## 8. Research Foundation

**Research Title:** TruthLens: An Explainable AI Framework for Online Content Credibility Analysis

**Authors:**
- S.P. Valli
- Giridharan S
- Harshan P

**Institution:** B. S. Abdur Rahman Crescent Institute of Science and Technology, Chennai, India.

The research explores the integration of transformer-based classification, external evidence retrieval, semantic similarity, LLM-based reasoning, and Explainable AI for online content credibility analysis.

### Research Focus

1. Transformer-based claim classification.
2. Contextual evidence retrieval.
3. Semantic comparison of claims and evidence.
4. LLM-assisted evidence reasoning.
5. SHAP-based model interpretation.
6. Integrated full-stack credibility analysis.

## 9. Installation and Local Setup

### Prerequisites

- Python 3.x
- Node.js and npm
- MongoDB
- Ollama
- Git

### Clone the Repository

```bash
git clone https://github.com/Giridharan14byte/TRUTHLENS.git

cd TRUTHLENS
```

### Backend Setup

Navigate to the backend directory and install the project dependencies:

```bash
pip install -r requirements.txt
```

Configure the required environment variables and MongoDB connection.

### Local LLM Setup

Download the Mistral model through Ollama:

```bash
ollama pull mistral
```

Ensure Ollama is running before executing the local AI pipeline.

### Run the Backend

Start the FastAPI application using the configured entry point.

```bash
uvicorn main:app --reload
```

### Frontend Setup

Navigate to the frontend directory:

```bash
npm install
npm run dev
```

Open the local application URL provided by the development server.

*Note: Confirm the actual project directories, dependency files, application entry point, and npm scripts before using these commands. The commands above assume a conventional project configuration.*

## 10. Limitations

- Transformer models can produce incorrect classifications.
- Retrieved evidence may be incomplete or outdated.
- Semantic similarity does not guarantee factual agreement.
- LLM-generated explanations may contain inaccuracies.
- SHAP explains classifier behavior, not objective truth.
- Final assessments depend on model quality, evidence sources, and decision logic.

TruthLens is intended as an AI-assisted analysis platform, not a replacement for authoritative fact-checking.

## 11. Future Scope

- Multilingual claim verification.
- Dynamic source credibility assessment.
- Multimodal image, audio, and video verification.
- Real-time misinformation monitoring.
- Advanced retrieval using hybrid search and reranking.
- Agent-based verification workflows.
- Feedback-driven model improvement.
- Model evaluation and performance monitoring.

## 12. Contributors

| Contributor | Contribution |
|---|---|
| S.P. Valli | Research and project development |
| Giridharan S | AI development and application engineering |
| Harshan P | Research and project development |

## 13. Author

**Giridharan S**

AI Developer | Python | Generative AI | LLM Applications | Explainable AI

GitHub: [Giridharan14byte](https://github.com/Giridharan14byte)

---

<p align="center">

**TRUTHLENS**

*Making AI-Based Content Verification More Transparent.*

**Analyze. Investigate. Understand.**

</p>

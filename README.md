# 🔍 TRUTHLENS

### Explainable AI for Online Content Credibility Analysis

**Verify Information. Examine Evidence. Understand AI Decisions.**

TruthLens is an Explainable Artificial Intelligence (XAI) platform designed to analyze the credibility of online information through transformer-based classification, evidence retrieval, semantic analysis, LLM-powered reasoning, and model explainability.

Unlike conventional text classification systems that simply return a prediction, TruthLens aims to make AI-assisted verification more transparent by presenting the classification result alongside relevant evidence, contextual reasoning, confidence information, and influential input features.

The platform integrates Natural Language Processing (NLP), Retrieval-Augmented Evidence Analysis, Large Language Models (LLMs), and Explainable AI into a unified content credibility analysis workflow.

\<p align="center">   \<a href="YOUR_LIVE_DEMO_URL">🌐 LIVE APPLICATION\</a> \&nbsp; • \&nbsp;   \<a href="YOUR_VIDEO_URL">▶ WATCH DEMO\</a> \&nbsp; • \&nbsp;   \<a href="YOUR_PAPER_URL">📄 RESEARCH PAPER\</a> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python](https://img.shields.io/badge/Python-3.x-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)" />   \<img src="[https://img.shields.io/badge/React-Frontend-61DAFB?logo=react](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)" />   \<img src="[https://img.shields.io/badge/Transformers-RoBERTa-yellow?logo=huggingface](https://img.shields.io/badge/Transformers-RoBERTa-yellow?logo=huggingface)" />   \<img src="[https://img.shields.io/badge/Explainable_AI-SHAP-purple](https://img.shields.io/badge/Explainable_AI-SHAP-purple)" />   \<img src="[https://img.shields.io/badge/LLM-Mistral-orange](https://img.shields.io/badge/LLM-Mistral-orange)" />   \<img src="[https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb](https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb)" /> \</p>

---

## 📌 Table of Contents

- [01. Project Overview](#-01-project-overview)
- [02. The Problem](#-02-the-problem)
- [03. Key Features](#-03-key-features)
- [04. System Architecture](#-04-system-architecture)
- [05. AI Verification Pipeline](#-05-ai-verification-pipeline)
- [06. Explainable AI](#-06-explainable-ai)
- [07. Application Walkthrough](#-07-application-walkthrough)
- [08. Live Demonstration](#-08-live-demonstration)
- [09. Technology Stack](#-09-technology-stack)
- [10. Research Foundation](#-10-research-foundation)
- [11. Installation and Local Setup](#-11-installation-and-local-setup)
- [12. Project Structure](#-12-project-structure)
- [13. Limitations and Considerations](#-13-limitations-and-considerations)
- [14. Future Roadmap](#-14-future-roadmap)
- [15. Contributors](#-15-contributors)
- [16. Author](#-16-author)

---

# 🔬 01. Project Overview

TruthLens explores how Artificial Intelligence can help people evaluate the credibility of online information while making the underlying decision process more understandable.

A submitted claim passes through multiple AI processing stages:

1. **Claim Understanding:** Analyze the submitted text using a transformer-based NLP model.
2. **AI Classification:** Generate an initial credibility-related classification.
3. **Evidence Retrieval:** Retrieve relevant external information for contextual analysis.
4. **Semantic Analysis:** Compare the submitted claim with retrieved information using sentence embeddings.
5. **LLM Reasoning:** Use Mistral to analyze the selected evidence and generate a contextual explanation.
6. **Verdict Generation:** Combine classification and evidence-analysis outputs through custom decision logic.
7. **Explainability:** Use SHAP to identify influential input features.
8. **History Management:** Store and retrieve verification results using MongoDB.

### The Core Philosophy

> An AI prediction should not be a black box. Users should be able to examine the evidence, understand the reasoning, and investigate the factors influencing the result.

**TruthLens is designed around three principles:**

| Principle                   | Objective                                                 |
| --------------------------- | --------------------------------------------------------- |
| Credibility Analysis        | Evaluate the characteristics of submitted information.    |
| Evidence-Oriented Reasoning | Introduce external context into the verification process. |
| Explainability              | Make model predictions more interpretable.                |

# ⚠️ 02. The Problem

The internet has transformed how information is created, distributed, and consumed. However, misleading claims, manipulated narratives, and unverified information can spread rapidly across digital platforms.

Traditional automated classification approaches have an important limitation: they can produce predictions without communicating the evidence or model behavior behind those predictions.

TruthLens explores a more transparent approach.

### Conventional Classification vs. TruthLens

| Conventional Classification | TruthLens Approach                      |
| --------------------------- | --------------------------------------- |
| Text-based prediction       | Transformer-based claim analysis        |
| Isolated model output       | Classification with contextual evidence |
| Limited explanation         | Evidence-based reasoning                |
| Black-box prediction        | SHAP-based feature interpretation       |
| Single-stage processing     | Multi-stage verification pipeline       |
| Limited historical context  | Persistent verification history         |

The objective is not to replace professional fact-checkers or authoritative sources. It is to provide an additional AI-assisted analysis layer that helps users investigate online claims.

# 🚀 03. Key Features

### 1. Transformer-Based Claim Classification

Uses RoBERTa to analyze linguistic and contextual characteristics of submitted claims and generate an initial classification.

### 2. Evidence Retrieval

Retrieves relevant external information to provide additional context for evaluating submitted claims.

### 3. Semantic Similarity Analysis

Uses sentence embeddings to compare claims with retrieved evidence and identify semantically relevant information.

### 4. LLM-Powered Evidence Reasoning

Integrates Mistral through Ollama to analyze selected evidence and generate contextual reasoning.

### 5. Verdict Fusion

Combines classification and evidence-analysis outputs through custom decision logic to generate a final assessment.

### 6. SHAP Explainability

Uses SHAP-based feature attribution to investigate which input features influence model predictions.

### 7. Verification History

Uses MongoDB to persist verification results and support retrieval of previously processed claims.

### 8. Full-Stack AI Application

Combines a React frontend, FastAPI backend, NLP models, LLM integration, and database persistence into one application.

---

# 🏗️ 04. System Architecture

TruthLens follows a modular AI application architecture in which frontend interaction, API orchestration, machine learning inference, evidence analysis, explainability, and persistence are handled through separate components.

### Architecture Overview

```mermaid
flowchart TB
    USER["User"]
    UI["React Frontend"]
    API["FastAPI Backend"]
    PRE["Claim Preprocessing"]

    MODEL["RoBERTa Classifier"]
    RET["External Evidence Retrieval"]
    EMB["Sentence Embeddings"]
    SIM["Semantic Similarity"]
    LLM["Mistral via Ollama"]

    FUSION["Verdict Fusion"]
    SHAP["SHAP Explainability"]
    DB[("MongoDB")]

    RESULT["Verification Result"]

    USER --> UI
    UI --> API
    API --> PRE

    PRE --> MODEL
    PRE --> RET

    RET --> EMB
    EMB --> SIM
    SIM --> LLM

    MODEL --> FUSION
    LLM --> FUSION

    MODEL --> SHAP

    FUSION --> RESULT
    SHAP --> RESULT

    RESULT --> API
    API --> DB
    API --> UI
    DB --> UI
```

### Architecture Components

| Component           | Responsibility                             |
| ------------------- | ------------------------------------------ |
| React               | User interface and visualization           |
| FastAPI             | API endpoints and backend orchestration    |
| Preprocessing       | Input normalization and preparation        |
| RoBERTa             | Transformer-based claim classification     |
| Evidence Retrieval  | Retrieval of relevant external information |
| Sentence Embeddings | Semantic representation of text            |
| Semantic Similarity | Claim-to-evidence comparison               |
| Mistral             | Evidence-oriented contextual reasoning     |
| Verdict Fusion      | Combination of analysis outputs            |
| SHAP                | Model feature attribution                  |
| MongoDB             | Verification history and persistence       |

**Architectural objective:** Separate individual AI capabilities into modular stages so that components can be independently evaluated, improved, and extended.

---

# 🧠 05. AI Verification Pipeline

TruthLens combines multiple AI techniques to explore content credibility from different perspectives.

### Pipeline at a Glance

| Stage | Processing                  | Technology            |
| ----- | --------------------------- | --------------------- |
| 01    | Claim preprocessing         | Python                |
| 02    | Initial classification      | RoBERTa               |
| 03    | External evidence retrieval | Information retrieval |
| 04    | Semantic representation     | Sentence Embeddings   |
| 05    | Claim-evidence comparison   | Semantic Similarity   |
| 06    | Contextual reasoning        | Mistral + Ollama      |
| 07    | Final assessment            | Custom Verdict Fusion |
| 08    | Model interpretation        | SHAP                  |
| 09    | Result persistence          | MongoDB               |

### Stage 01 — Claim Preprocessing

The submitted text is prepared for downstream AI processing.

This stage establishes a consistent input representation for classification and evidence analysis.

### Stage 02 — Transformer-Based Classification

RoBERTa analyzes the submitted claim using contextual language representations.

The classifier generates an initial prediction and associated confidence information.

### Stage 03 — Evidence Retrieval

Relevant external information is retrieved to provide additional context for the submitted claim.

The retrieved material becomes the input for subsequent semantic analysis.

### Stage 04 — Semantic Similarity Analysis

Sentence embeddings transform claims and retrieved evidence into vector representations.

Semantic similarity helps identify relevant relationships between the original claim and retrieved information.

This provides a contextual comparison beyond simple keyword matching.

### Stage 05 — LLM-Based Evidence Reasoning

Mistral, executed locally through Ollama, analyzes the selected evidence and generates a contextual reasoning output.

The objective is to make the evidence-analysis stage more understandable through natural-language explanations.

### Stage 06 — Verdict Fusion

The system combines the initial classifier output and evidence-analysis output using custom decision logic.

The resulting assessment is presented through the application interface.

### Stage 07 — Explainability

SHAP is used to examine feature contributions associated with the model's prediction.

This provides additional insight into how the classifier responds to the submitted text.

### Stage 08 — Result Persistence

MongoDB stores processed verification results, enabling users to revisit previously analyzed claims.

---

# 🔍 06. Explainable AI — Understanding Model Decisions

One of the central research motivations behind TruthLens is improving the interpretability of AI-assisted content credibility analysis.

A classification result alone does not necessarily explain why a model produced a particular prediction.

TruthLens incorporates SHAP to investigate the contribution of individual input features to model predictions.

### SHAP-Based Feature Attribution

SHAP (SHapley Additive exPlanations) is an explainability framework based on Shapley values from cooperative game theory.

It estimates how individual features contribute to a model's output relative to a reference prediction.

In a text-classification setting, feature attribution can help identify influential words or tokens.

### What Users Can Examine

- Initial model prediction.
- Classification confidence information.
- Influential words or tokens.
- Feature contributions to the prediction.
- Supporting and contradicting contextual evidence.
- LLM-generated evidence analysis.

**Important distinction:** SHAP explains aspects of the classifier's behavior. It does not independently establish whether a real-world claim is true or false.

---

# 🖥️ 07. Application Walkthrough

The following screenshots illustrate the main application modules.

> Replace the image paths below with actual screenshots captured from the working application.

### 01. Application Homepage



The homepage introduces the TruthLens platform and provides an interface for submitting information for credibility analysis.

### 02. Claim Submission



Users submit textual claims for processing through the verification pipeline.

### 03. AI Classification and Final Verdict



Displays the classification output and the resulting assessment generated by the verification workflow.

### 04. Evidence Analysis



Presents relevant retrieved information used during contextual claim analysis.

### 05. Explainability Dashboard



Visualizes SHAP-based feature attribution to help users investigate influential input features.

### 06. Verification History



Provides access to previously stored verification results.

---

# 🎬 08. Live Demonstration

### Watch TruthLens in Action



**Suggested demonstration flow:**

1. Explore the TruthLens application.
2. Submit an online claim.
3. Examine the initial AI classification.
4. Review retrieved contextual evidence.
5. Inspect the final assessment.
6. Explore SHAP-based explainability.
7. Review previously stored verification results.

### Deployment and Execution Details

**Public Application:** YOUR_LIVE_DEMO_URL

The currently available public demonstration showcases the deployed interface and previously processed verification results stored in MongoDB.

The complete local development environment supports new claim processing through the RoBERTa classifier, evidence retrieval, SHAP explainability, and Mistral through Ollama.

**Deployment transparency:** The public demonstration should not be interpreted as executing the complete local AI inference pipeline unless those components are separately deployed and enabled in the hosted environment.

---

# 🛠️ 09. Technology Stack

TruthLens combines frontend engineering, backend API development, NLP, LLM integration, explainability, and database technologies.

### Frontend

| Technology | Purpose               |
| ---------- | --------------------- |
| React      | Component-based UI    |
| JavaScript | Application logic     |
| HTML5      | Application structure |
| CSS3       | Interface styling     |

### Backend and API

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core AI development            |
| FastAPI    | Backend API framework          |
| REST APIs  | Frontend-backend communication |

### Artificial Intelligence and NLP

| Technology                | Purpose                          |
| ------------------------- | -------------------------------- |
| RoBERTa                   | Transformer-based classification |
| Hugging Face Transformers | NLP model integration            |
| Sentence Embeddings       | Semantic text representation     |
| SHAP                      | Explainable AI                   |
| Mistral                   | LLM-based reasoning              |
| Ollama                    | Local LLM execution              |

### Database and Persistence

| Technology | Purpose                     |
| ---------- | --------------------------- |
| MongoDB    | Verification result storage |

---

# 📚 10. Research Foundation

### Research Title

**TruthLens: An Explainable AI Framework for Online Content Credibility Analysis**

**Authors:**

- S.P. Valli
- Giridharan S
- Harshan P

**Institution:**

B. S. Abdur Rahman Crescent Institute of Science and Technology, Chennai, India.

### Research Motivation

The research explores the integration of transformer-based classification, external evidence retrieval, semantic similarity, LLM-based reasoning, and Explainable AI for online content credibility analysis.

The central research objective is to explore how multiple AI techniques can be combined to make automated content analysis more transparent and evidence-oriented.

### Research Contributions

1. Integration of transformer-based NLP classification.
2. Contextual evidence retrieval and semantic comparison.
3. LLM-assisted evidence reasoning.
4. Combination of classification and evidence-analysis outputs.
5. SHAP-based model interpretation.
6. A full-stack application for interactive credibility analysis.

**Research Paper:** YOUR_PAPER_URL

---

# ⚙️ 11. Installation and Local Setup

Follow the steps below to prepare the local development environment.

### Prerequisites

Ensure the following software is installed:

- Python 3.x
- Node.js and npm
- MongoDB
- Ollama
- Mistral model configured through Ollama
- Git

### Step 01 — Clone the Repository

```bash
git clone https://github.com/Giridharan14byte/TRUTHLENS.git

cd TRUTHLENS
```

### Step 02 — Configure the Backend

Navigate to the backend directory and install the dependencies using the repository's actual requirements file.

```bash
pip install -r requirements.txt
```

Configure the required environment variables and MongoDB connection.

### Step 03 — Configure the Local LLM

Install Ollama and download the Mistral model:

```bash
ollama pull mistral
```

Ensure the Ollama service is running before invoking the local LLM pipeline.

### Step 04 — Start the Backend

Start the FastAPI application using the configured entry point.

For example, if the application entry point is `main.py`:

```bash
uvicorn main:app --reload
```

### Step 05 — Start the Frontend

Navigate to the frontend directory:

```bash
npm install
npm run dev
```

### Step 06 — Access the Application

Open the local frontend URL displayed by the development server.

**Note:** The commands above are illustrative. Confirm the actual repository directory names, requirements file, FastAPI entry point, npm scripts, and environment variable names before publishing these instructions as verified setup documentation.

---

# 📂 12. Project Structure

The following is a conceptual organization of the major application components. Update it to match the actual repository structure.

```text
TRUTHLENS/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── backend/
│   ├── main.py
│   ├── models/
│   ├── services/
│   ├── routes/
│   ├── explainability/
│   └── requirements.txt
│
├── assets/
│   ├── screenshots/
│   └── video-thumbnail.png
│
├── research/
│
├── README.md
└── .gitignore
```

---

# ⚖️ 13. Limitations and Considerations

TruthLens is an AI-assisted credibility analysis platform and should not be considered an authoritative fact-checking authority.

Some important considerations:

- Transformer classification can produce incorrect predictions.
- Retrieved information may be incomplete, outdated, or unreliable.
- Semantic similarity does not establish factual agreement.
- LLM-generated explanations may contain inaccuracies.
- SHAP feature attribution explains model behavior, not objective truth.
- Final assessments depend on the quality of the underlying models, evidence sources, and decision logic.

Users should independently examine important claims and consult authoritative sources before making consequential decisions.

---

# 🔮 14. Future Roadmap

TruthLens provides a foundation for exploring more advanced AI-based content verification capabilities.

### Planned Enhancements

| Enhancement                | Description                                                              |
| -------------------------- | ------------------------------------------------------------------------ |
| Multilingual Verification  | Support for claims across multiple languages.                            |
| Dynamic Source Credibility | Evaluate the reliability and provenance of evidence sources.             |
| Multimodal Verification    | Analyze images, audio, and video alongside text.                         |
| Real-Time Monitoring       | Explore continuous misinformation monitoring.                            |
| Advanced RAG               | Improve evidence retrieval using hybrid search and reranking.            |
| Agentic Verification       | Explore specialized AI agents for retrieval, analysis, and verification. |
| Feedback-Driven Learning   | Investigate user feedback for continuous model improvement.              |
| Evaluation Framework       | Introduce systematic model evaluation and monitoring.                    |

*These are proposed future enhancements, not claims about currently implemented functionality.*

---

# 👨‍💻 15. Contributors

| Contributor  | Contribution                               |
| ------------ | ------------------------------------------ |
| S.P. Valli   | Research and project development           |
| Giridharan S | AI development and application engineering |
| Harshan P    | Research and project development           |

---

# 👨‍🚀 16. Author

### Giridharan S

**AI Developer | Python | Generative AI | LLM Applications | Explainable AI**

Interested in building intelligent applications that combine machine learning, LLMs, evidence retrieval, and practical software engineering.

- **GitHub:** [https://github.com/Giridharan14byte](https://github.com/Giridharan14byte)

---

\<p align="center">

### TRUTHLENS

**Making AI-Based Content Verification More Transparent.**

*Analyze. Investigate. Understand.*

\</p>

---

\<p align="center">
&#x20; ⭐ If you find this project interesting, consider starring the repository.
\</p>

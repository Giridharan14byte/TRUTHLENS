# TRUTHLENS
### Explainable AI for Online Content Credibility Analysis

**Verify information. Examine evidence. Understand AI decisions.**

TruthLens is an Explainable AI-powered content credibility analysis platform that combines transformer-based claim classification, evidence retrieval, semantic similarity, evidence-based reasoning and SHAP explainability to evaluate online information.

Rather than presenting an isolated AI prediction, TruthLens aims to make the verification process transparent by showing the prediction, relevant evidence, reasoning and influential words behind the model's output.

<p align="center">
  <a href="YOUR_LIVE_DEMO_URL">LIVE APPLICATION</a> &nbsp; | &nbsp;
  <a href="YOUR_VIDEO_URL">WATCH DEMO</a> &nbsp; | &nbsp;
  <a href="YOUR_PAPER_URL">RESEARCH PAPER</a>
</p>

---

## 01 — The Product

<!-- Add your actual application home-page screenshot here -->
![TruthLens Application](assets/screenshots/home.png)

Online information spreads faster than it can be manually verified. Traditional automated classification systems can provide predictions without explaining why a claim was classified in a particular way.

TruthLens approaches this problem through a hybrid verification framework:

- Transformer-based linguistic analysis.
- Retrieval of relevant external evidence.
- Contextual comparison between claims and evidence.
- Evidence-based reasoning using a locally hosted LLM.
- Explainability through SHAP.
- Persistent verification history using MongoDB.

The objective is to make AI-assisted credibility assessment more interpretable and evidence-oriented.

## 02 — System Architecture

```mermaid
flowchart TB
    U[User Interface - React]
    API[FastAPI Backend]
    PRE[Claim Preprocessing]

    MODEL[RoBERTa Classifier]
    RET[Evidence Retrieval]
    SEM[Semantic Similarity]
    LLM[Mistral - Ollama]
    FUSION[Verdict Fusion]
    SHAP[SHAP Explainability]
    DB[(MongoDB)]

    U --> API
    API --> PRE
    PRE --> MODEL
    PRE --> RET
    RET --> SEM
    SEM --> LLM
    MODEL --> FUSION
    LLM --> FUSION
    MODEL --> SHAP
    FUSION --> API
    SHAP --> API
    API --> DB
    DB --> U
```

The architecture separates claim classification, evidence analysis, reasoning, explainability and persistence into distinct processing stages.

## 03 — AI Verification Pipeline

| Stage | Processing | Technology |
|---|---|---|
| 01 | Claim preprocessing | Python |
| 02 | Claim classification | RoBERTa |
| 03 | Evidence retrieval | External information sources |
| 04 | Contextual comparison | Sentence embeddings |
| 05 | Evidence reasoning | Mistral via Ollama |
| 06 | Verdict fusion | Custom decision logic |
| 07 | Model interpretation | SHAP |
| 08 | Result persistence | MongoDB |

### Claim Classification

RoBERTa analyzes the linguistic and contextual characteristics of the submitted claim and produces an initial prediction with a confidence score.

### Evidence Retrieval and Semantic Analysis

Relevant external information is retrieved and processed. Semantic similarity is used to compare the claim with retrieved evidence and identify relevant supporting or contradicting information.

### Evidence-Based Reasoning

Mistral, running locally through Ollama, processes the selected evidence to produce an evidence-grounded reasoning output and summary.

### Verdict Fusion

The classification output and evidence-based reasoning are combined using the system's decision logic to produce the final assessment.

### Explainable AI

SHAP provides token-level feature importance to help users understand which parts of the input influenced the model's prediction.

## 04 — Application Walkthrough

<!-- Replace each placeholder with a real screenshot from the application. -->

| Application Module | Screenshot |
|---|---|
| Home and claim input | `assets/screenshots/home.png` |
| Claim submission | `assets/screenshots/claim-input.png` |
| AI classification and final verdict | `assets/screenshots/verdict.png` |
| Retrieved supporting evidence | `assets/screenshots/evidence.png` |
| SHAP explainability | `assets/screenshots/explainability.png` |
| Verification history | `assets/screenshots/history.png` |

### Final Verdict

![Final Verdict](assets/screenshots/verdict.png)

### Evidence Retrieval

![Retrieved Evidence](assets/screenshots/evidence.png)

### SHAP Explainability

![Explainability](assets/screenshots/explainability.png)

## 05 — Demonstration

### Watch TruthLens in Action

[![TruthLens Product Demonstration](assets/video-thumbnail.png)](YOUR_VIDEO_URL)

**Suggested demonstration sequence:**

1. Explore the application.
2. Submit a claim for verification.
3. Examine the AI classification.
4. Review supporting and contradicting evidence.
5. Inspect the final verdict and explanation.
6. Explore token-level SHAP results.
7. Review stored verification history.

### Live Demo

**Public application:** YOUR_LIVE_DEMO_URL

The public demonstration currently showcases previously processed verification results stored in MongoDB. It demonstrates the deployed interface and retrieval of saved analysis results.

**Local AI execution:** The full local environment supports new claim processing through the RoBERTa model, evidence retrieval, SHAP and Mistral via Ollama.

The public demo should not be interpreted as executing the local Ollama pipeline unless that capability is separately deployed.

## 06 — Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React, JavaScript, HTML, CSS |
| Backend | Python, FastAPI |
| NLP Classification | RoBERTa, Hugging Face Transformers |
| Semantic Representation | Sentence Embeddings |
| Explainability | SHAP |
| Large Language Model | Mistral |
| Local LLM Runtime | Ollama |
| Database | MongoDB |
| API Architecture | REST |

## 07 — Research Foundation

**Research title:** TruthLens: An Explainable AI Framework for Online Content Credibility Analysis

**Authors:** S.P. Valli, Giridharan S, Harshan P

**Institution:** B.S. Abdur Rahman Crescent Institute of Science and Technology, Chennai, India.

The research explores the integration of transformer-based classification, external evidence retrieval, semantic similarity, evidence-grounded reasoning and explainable AI for online content credibility analysis.

## 08 — Running Locally

### Prerequisites

- Python
- Node.js and npm
- MongoDB
- Ollama
- Mistral model downloaded through Ollama

### Setup

```bash
git clone https://github.com/Giridharan14byte/TRUTHLENS.git
cd TRUTHLENS
```

Install backend dependencies using the actual backend requirements file, configure the required environment variables, and start the FastAPI application using its configured entry point.

In a separate terminal, install the frontend dependencies and start the React development server using its configured npm scripts.

> Exact setup commands, directory paths and environment variable names will be documented after matching them to the repository implementation.

## 09 — Future Scope

- Multilingual claim verification.
- Dynamic source credibility assessment.
- Multimodal image, audio and video verification.
- Real-time misinformation monitoring.
- Feedback-driven model improvement.

## 10 — Author

**Giridharan S**

AI Developer | Python | Generative AI | LLM Applications | Explainable AI

GitHub: https://github.com/Giridharan14byte

---

<p align="center">
  <strong>TRUTHLENS</strong><br/>
  Making AI-based content verification more transparent.
</p>

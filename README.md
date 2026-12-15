# TruthLens – Explainable AI for Online Content Credibility Analysis

\<p align="center">   \<img src="assets/truthlens-banner.png" alt="TruthLens Banner" width="100%"> \</p>

\<p align="center">   \<strong>An AI-powered platform for transparent, evidence-grounded claim verification.\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-Backend-blue?logo=python](https://img.shields.io/badge/Python-Backend-blue?logo=python)">   \<img src="[https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi)">   \<img src="[https://img.shields.io/badge/React-Frontend-61DAFB?logo=react](https://img.shields.io/badge/React-Frontend-61DAFB?logo=react)">   \<img src="[https://img.shields.io/badge/AI-RoBERTa-orange](https://img.shields.io/badge/AI-RoBERTa-orange)">   \<img src="[https://img.shields.io/badge/Explainability-SHAP-purple](https://img.shields.io/badge/Explainability-SHAP-purple)">   \<img src="[https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb](https://img.shields.io/badge/Database-MongoDB-green?logo=mongodb)"> \</p>

\<p align="center">   \<a href="YOUR_DEPLOYED_FRONTEND_URL">Live Demo\</a> •   \<a href="YOUR_DEMO_VIDEO_URL">Demo Video\</a> •   \<a href="YOUR_GITHUB_REPOSITORY_URL">Source Code\</a> \</p>

---

## Overview

TruthLens is an Explainable Artificial Intelligence (XAI)-based content credibility analysis platform designed to evaluate claims, retrieve relevant evidence, and explain how an AI system arrives at its conclusions.

Instead of relying exclusively on a machine learning prediction, TruthLens combines transformer-based classification, external evidence retrieval, semantic similarity analysis, evidence-based reasoning, and SHAP explainability.

The platform aims to make automated claim verification more transparent, understandable, and evidence-driven.

## Key Features

- **AI-Based Claim Classification:** Uses a fine-tuned RoBERTa model to analyze claims and estimate their credibility.
- **Evidence Retrieval:** Retrieves relevant information from external news and fact-checking sources.
- **Semantic Similarity:** Compares claims with retrieved evidence based on contextual meaning.
- **Evidence-Based Reasoning:** Uses Mistral through Ollama in the local AI pipeline to reason over retrieved evidence.
- **Verdict Fusion:** Combines model predictions and evidence-based reasoning to produce a final assessment.
- **SHAP Explainability:** Highlights influential words and phrases behind the model's prediction.
- **Evidence-Grounded Summarization:** Generates readable explanations based on the available evidence.
- **MongoDB Persistence:** Stores verification history and associated analysis results.

## How It Works

```mermaid
flowchart TD
    A[User submits a claim] --> B[FastAPI Backend]
    B --> C[Claim Preprocessing]
    C --> D[RoBERTa Classification]
    C --> E[Evidence Retrieval]
    E --> F[Evidence Cleaning and Filtering]
    F --> G[Semantic Similarity Analysis]
    G --> H[Mistral via Ollama]
    D --> I[Verdict Fusion Engine]
    H --> I
    I --> J[Final Credibility Assessment]
    D --> K[SHAP Explainability]
    J --> L[Evidence-Grounded Summary]
    K --> M[Result Presentation]
    L --> M
    J --> N[MongoDB]
    M --> O[React Frontend]
    N --> P[Verification History]
```

## Technology Stack

| Component          | Technologies                                                                |
| ------------------ | --------------------------------------------------------------------------- |
| Frontend           | React, JavaScript, HTML, CSS                                                |
| Backend            | Python, FastAPI                                                             |
| Classification     | RoBERTa, Hugging Face Transformers                                          |
| Semantic Analysis  | Sentence Embeddings, Semantic Similarity                                    |
| Explainability     | SHAP                                                                        |
| Evidence Reasoning | Mistral, Ollama                                                             |
| Evidence Retrieval | External information sources                                                |
| Database           | MongoDB                                                                     |
| API Communication  | REST APIs                                                                   |
| Deployment         | Vercel (frontend), Render (backend) – planned/deployed status to be updated |

## Verification Pipeline

### 1. Claim Processing

The submitted claim is validated and prepared for downstream AI processing.

### 2. AI Classification

RoBERTa analyzes the input and produces a prediction with a confidence score.

### 3. Evidence Retrieval

Relevant information is retrieved from external sources to provide factual context.

### 4. Semantic Similarity Analysis

The system compares the submitted claim with retrieved evidence to identify relevant supporting or contradicting information.

### 5. Evidence-Based Reasoning

In the full local pipeline, Mistral running through Ollama analyzes the retrieved evidence and generates a grounded explanation.

### 6. Verdict Fusion

The system combines the classification output and evidence-based reasoning to generate the final credibility assessment.

### 7. Explainability

SHAP identifies influential input tokens and helps users understand the model's prediction.

### 8. Result Storage

The verification result and associated information are stored in MongoDB for history and retrieval.

## Application Screenshots

### 1. Home Page

\<!-- Replace with your actual screenshot -->



### 2. Claim Verification



### 3. Final Verification Result



### 4. Evidence Sources



### 5. SHAP Explainability



### 6. Verification History



## Live Demo

**Public Demo:** [Open TruthLens](YOUR_DEPLOYED_FRONTEND_URL)

The public demonstration environment is designed to showcase previously processed verification results stored in MongoDB. It demonstrates the user interface, result presentation, evidence, explainability outputs, and verification history.

**Full Local AI Pipeline:** The local development environment supports new claim processing through the RoBERTa model, evidence retrieval, SHAP explainability, and Mistral via Ollama.

> Note: The public demo and the full local AI pipeline have different execution capabilities. The public demo should not be interpreted as running the local Ollama model unless that functionality is separately deployed.

## Demo Video



The demonstration covers:

- Application introduction
- Submitting a claim
- Viewing the credibility assessment
- Exploring supporting evidence
- Understanding SHAP-based explanations
- Viewing saved verification history

## Local Development

### Prerequisites

- Python
- Node.js and npm
- MongoDB connection
- Ollama
- Mistral model downloaded locally

### Backend

1. Clone the repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd TRUTHLENS
```

2. Navigate to the backend directory.

```bash
cd BACKEND
```

3. Create and activate a Python virtual environment.

```bash
python -m venv venv
```

4. Install the dependencies listed in the backend requirements file.

```bash
pip install -r requirements.txt
```

5. Configure your environment variables using the project's environment configuration template.

6. Start the FastAPI application using the entry point configured in the project.

### Frontend

1. Open a separate terminal.
2. Navigate to the React frontend directory.
3. Install dependencies.

```bash
npm install
```

4. Configure the backend API URL in the frontend environment.
5. Start the development server using the project's configured npm script.

> The exact entry point, frontend directory, environment variable names, and run commands should match the actual repository configuration.

## Project Structure

```text
TRUTHLENS/
│
├── BACKEND/
│   ├── API/
│   ├── models/
│   ├── services/
│   ├── roberta_model/       # Local model artifacts; excluded from Git
│   └── ...
│
├── FRONTEND/
│   ├── src/
│   ├── public/
│   └── ...
│
├── assets/
│   ├── truthlens-banner.png
│   ├── truthlens-video-thumbnail.png
│   └── screenshots/
│
├── .gitignore
└── README.md
```

*This is a documentation outline; adjust it to reflect the actual repository folders.*

## Important Notes

- Large model weights should not be committed directly to GitHub.
- Keep API keys, database credentials, and secrets in environment variables.
- Do not expose local Ollama services or private database credentials publicly.
- A predicted verdict is an AI-assisted assessment, not a substitute for professional fact-checking.
- Evidence quality, source reliability, and publication dates matter when interpreting verification results.

## Research Publication

**Title:** TruthLens: An Explainable AI Framework for Online Content Credibility Analysis

**Authors:** S.P. Valli, Giridharan S, Harshan P

**Institution:** B.S. Abdur Rahman Crescent Institute of Science and Technology, Chennai, Tamil Nadu.

## Future Improvements

- Advanced multilingual claim verification
- Dynamic source credibility scoring
- Multimodal image, audio, and video verification
- Real-time misinformation monitoring
- Feedback-driven model improvement

## Author

**Giridharan S**

AI Developer | Python | Generative AI | Explainable AI | LLM Applications

- GitHub: [https://github.com/Giridharan14byte](https://github.com/Giridharan14byte)
- LinkedIn: YOUR_LINKEDIN_PROFILE_URL

---

\<p align="center">
&#x20; \<strong>TruthLens — Making AI-Based Verification More Transparent.\</strong>
\</p>

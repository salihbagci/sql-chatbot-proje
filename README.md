# SQL Tutor — AI-Powered SQL Learning Assistant

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![OpenAI](https://img.shields.io/badge/OpenAI-API-412991) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)

An interactive Turkish-language educational prototype that uses a large language model to explain SQL concepts, generate example queries and create topic-specific multiple-choice questions.

## Features

- SQL question answering through the OpenAI Chat Completions API.
- Domain-specific prompts designed to keep responses focused on SQL.
- Quiz generation with four answer options and an answer key.
- Two-tab Streamlit interface and standalone command-line quiz generator.
- API key configuration via environment variables.

## Architecture

```mermaid
flowchart TD
    A[Streamlit UI] --> B[SQL question]
    A --> C[Topic selection]
    B --> D[SQL explanation prompt]
    C --> E[Quiz generation prompt]
    D --> F[OpenAI API]
    E --> F
    F --> G[Explanation or multiple-choice question]
    G --> A
```

## Supported quiz topics

INNER JOIN, LEFT JOIN, GROUP BY, ORDER BY, WHERE, PRIMARY KEY and FOREIGN KEY.

## Repository structure

| Path | Purpose |
|---|---|
| `app.py` | Streamlit chatbot and quiz UI |
| `prompts.py` | Reusable SQL prompt builder |
| `main.py` | Legacy command-line chatbot |
| `soru_uret.py` | Command-line question generator |
| `requirements.txt` | Python dependencies |

## Getting started

```bash
git clone https://github.com/salihbagci/sql-chatbot-proje.git
cd sql-chatbot-proje
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

Copy `.env.example` to `.env` and supply your own OpenAI API key:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

Never commit your real key. The repository ignores `.env`. API usage may incur charges.

```bash
python -m streamlit run app.py
```

For command-line quiz generation:

```bash
python soru_uret.py
```

Example chatbot input: *INNER JOIN ve LEFT JOIN arasındaki fark nedir?*

## Current implementation and limitations

The application currently references GPT-3.5-Turbo. Access to that model depends on the API account and model availability; change the model identifier in the code to a supported model if needed. The legacy `main.py` uses an older OpenAI SDK interface and may not work with the latest SDK. The Streamlit app and quiz script use the newer client interface.

This is a prompt-based educational prototype, not a RAG system or SQL execution engine. The original chatbot does not connect to a database or grade responses; the separate practice lab below adds local SQLite execution and result-based grading. Neither guarantees correct answers. Topic restrictions are prompt-based rather than a security boundary. No quantitative evaluation or live deployment has been verified.

## Roadmap

- [ ] Unify API client code and make model selection configurable.
- [ ] Add structured quiz output and answer validation.
- [ ] Add automated tests and dependency version pinning.
- [x] Add local read-only SQL practice exercises.
- [ ] Add screenshots and a reproducible demo.

## Author

Salih Bağcı — [GitHub](https://github.com/salihbagci)

## Interactive SQL practice lab

The standalone practice app uses a disposable in-memory SQLite database, read-only authorizer, restricted functions, query budget and result limit. It compares result multisets against reference queries on the sample dataset. This is a local learning prototype, not a hardened multi-tenant sandbox or proof of SQL semantic equivalence. No API key is needed for this module.

```bash
python -m unittest test_practice -v
python -m streamlit run practice_app.py
```

## Lightweight local demo and Docker

The practice demo runs the local SQLite exercises without an OpenAI API key.

```bash
python -m pip install -r requirements-demo.txt
python -m streamlit run practice_app.py
```

Or use Docker:

```bash
docker build -t sql-chatbot-proje-demo .
docker run --rm -p 127.0.0.1:8501:8501 sql-chatbot-proje-demo
```

Open http://localhost:8501. The Docker image contains only the lightweight demo, not the full LLM/API application. GitHub Actions is configured to run core unit tests on Python 3.11 and 3.12 on pushes and pull requests. See the Actions tab for actual run results.

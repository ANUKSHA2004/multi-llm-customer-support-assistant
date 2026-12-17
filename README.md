# Multi-LLM Customer Support Assistant

An AI-powered customer support application that integrates Llama, Granite, and Mistral using LangChain, IBM watsonx.ai, and Flask to generate structured and context-aware customer support responses.

## Overview

This project demonstrates the integration of multiple Large Language Models (LLMs) into a web-based customer support application. It enables users to select different AI models, analyze customer inquiries, generate summaries, evaluate sentiment, and recommend appropriate support actions.

## Features

- Multi-LLM integration: Llama, Granite, and Mistral
- Customer inquiry summarization
- Sentiment analysis
- AI-powered response generation
- Recommended support actions
- Structured JSON output
- Model-specific prompt engineering
- Model response time tracking
- Interactive chat interface
- REST API and exception handling

## Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| LangChain | LLM orchestration |
| IBM watsonx.ai | Foundation model integration |
| Flask | Backend and REST API |
| Pydantic | Output schema definition |
| HTML | Web interface |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| JSON | Structured data exchange |

## System Architecture

```mermaid
flowchart TD
    A[Customer Inquiry] --> B[Web Interface]
    B --> C[Flask API]
    C --> D[LangChain Prompt Template]
    D --> E{Model Selection}
    E --> F[Llama]
    E --> G[Granite]
    E --> H[Mistral]
    F --> I[JSON Output Parser]
    G --> I
    H --> I
    I --> J[Structured Response]
    J --> K[Customer Support Interface]
```

## Project Structure

```text
multi-llm-customer-support-assistant/
│
├── app.py
├── model.py
├── config.py
├── llm_test.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── script.js
│   └── styles.css
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Application Workflow

1. The user enters a customer inquiry.
2. The user selects an available LLM.
3. Flask receives the request through the API.
4. LangChain prepares the model-specific prompt.
5. The selected model generates a response.
6. The JSON output parser structures the response.
7. The application returns the summary, sentiment,
   recommended action, response, and processing time.

## Installation

### 1. Create a Virtual Environment

```bash
python -m venv venv
```

### 2. Activate the Environment

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure IBM watsonx.ai

Configure the required credentials, project ID,
service URL, and model IDs.

Do not expose API keys or credentials in the repository.

### 5. Run the Application

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000
```

## API Reference

### Generate AI Response

Endpoint:

```http
POST /generate
```

Example Request:

```json
{
    "message": "My order has not been delivered.",
    "model": "llama"
}
```

Illustrative Response:

```json
{
    "summary": "Customer reports a delayed delivery.",
    "sentiment": 2,
    "action": "Verify the order and delivery status.",
    "response": "We apologize for the delay. Please provide your order ID.",
    "duration": 1.85
}
```

Actual responses and processing times may vary.

## Key Concepts Implemented

- Large Language Models
- Generative AI
- Multi-Model Integration
- Prompt Engineering
- LangChain Expression Language (LCEL)
- Structured Output Generation
- JSON Output Parsing
- Sentiment Analysis
- REST API Development
- Frontend and Backend Integration
- Error Handling

## Future Enhancements

- Retrieval-Augmented Generation (RAG)
- Agentic AI workflows
- Intelligent model routing
- Conversation memory
- Automated LLM evaluation
- LangSmith monitoring and observability
- Docker containerization
- Cloud deployment
- Model performance and cost comparison

## Project Status

- Initial LLM response testing completed.
- Structured JSON output integration implemented.
- End-to-end application testing pending.


## Author

**Anuksha K**

M.Tech Data Science | B.Tech Artificial Intelligence
and Data Science

Interests: Generative AI, Large Language Models,
Agentic AI, Machine Learning, and AI Engineering.

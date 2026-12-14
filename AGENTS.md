# AGENTS.md

## Project Overview

Daily Brew is a coffee e-commerce and AI chatbot project.

It contains two main parts:

- Part A: A responsive, JSON-driven coffee product page with an offer banner.
- Part B: An AI-powered customer support chatbot using Retrieval-Augmented Generation (RAG).

## Project Structure

- `part-a/`: Product page, CSS, JavaScript, product JSON files, and offer configuration.
- `kb/`: Knowledge base documents used by the chatbot.
- `eval/`: Evaluation questions and expected answers.
- `ai-logs/`: AI coding session logs.
- `baseline.py`: Baseline chatbot implementation.
- `improved.py`: Improved chatbot implementation.
- `retrieval.py`: Knowledge retrieval logic.
- `llm.py`: Groq API integration.
- `compare.py`: Baseline and improved performance comparison.
- `evaluate.py`: Manual answer quality evaluation.
- `test_ai.py`: Chatbot testing.
- `config.json`: Project configuration.

## Coding Instructions

- Keep the code simple, readable, and beginner-friendly.
- Use Python for chatbot functionality.
- Use HTML, CSS, and JavaScript for the product page.
- Keep product information in JSON files.
- Reuse existing project structure.
- Do not unnecessarily change completed features.
- Handle missing knowledge safely.
- Do not invent product information, prices, delivery details, or refund promises.

## Chatbot Instructions

- Retrieve relevant knowledge before generating an answer.
- Use only the available knowledge base for factual product answers.
- Support English and Hinglish questions.
- Keep answers clear and concise.
- If relevant knowledge is unavailable, provide a safe fallback.
- Do not make unsupported promises about refunds or orders.

## Running Instructions

1. Install dependencies:

   `pip install -r requirements.txt`

2. Configure the Groq API key in `.env`.

3. Run the baseline chatbot:

   `python baseline.py`

4. Run the improved chatbot:

   `python improved.py`

5. Compare results:

   `python compare.py`

6. Evaluate answer quality:

   `python evaluate.py`

## Security Rules

- Never hardcode API keys.
- Never expose API keys in source code or documentation.
- Never commit `.env` to GitHub.
- Use `.env.example` for environment variable documentation.

## Important

Before changing code, inspect the existing implementation. Preserve working functionality and test changes using the evaluation questions.

# Daily Brew – Coffee Product Page & AI Chatbot

## Project Overview

Daily Brew is a coffee e-commerce demo with two main components:

- **Part A:** A responsive, JSON-driven coffee product page with product selection and a configurable promotional banner.
- **Part B:** An AI-powered customer support chatbot using Retrieval-Augmented Generation (RAG).

The chatbot retrieves relevant information from a knowledge base before answering customer questions. It supports English and Hinglish and uses a combination of retrieval, rule-based responses, and an LLM.

## Features

### Part A – Product Page

- Responsive product page
- JSON-based product information
- Product selection
- Configurable promotional banner
- Automatic offer visibility based on configured dates
- Add-to-cart interaction

### Part B – AI Chatbot

- Knowledge base retrieval
- English and Hinglish question support
- Baseline and improved chatbot comparison
- Rule-based answers for common questions
- LLM integration using Groq
- Token usage and response-time measurement
- Manual answer quality evaluation

## Project Structure

```text
brew-buddy/
├── AGENTS.md
├── AI_NOTES.md
├── README.md
├── .env.example
├── ai-logs/
├── part-a/
├── kb/
├── eval/
├── baseline.py
├── improved.py
├── retrieval.py
├── llm.py
├── compare.py
├── evaluate.py
├── test_ai.py
├── config.json
└── requirements.txt
```

## Requirements

- Python 3
- pip
- Groq API key
- Web browser

## Run in Under 5 Minutes

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd brew-buddy
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create a `.env` file in the project root using `.env.example` as a template.

Add your Groq API key:

```text
GROQ_API_KEY=your_api_key_here
```

Never commit the actual `.env` file.

### 4. Run the improved chatbot

```bash
python improved.py
```

### 5. Run the baseline chatbot

```bash
python baseline.py
```

### 6. Compare chatbot performance

```bash
python compare.py
```

### 7. Evaluate answer quality

```bash
python evaluate.py
```

### 8. Open Part A

Open `part-a/index.html` in a browser.

## Evaluation Results

The chatbot was evaluated using a 15-question test set.

| Metric                | Baseline | Improved |
| --------------------- | -------: | -------: |
| Accuracy              |   86.67% |     100% |
| Average input tokens  |   757.93 |   253.93 |
| Average output tokens |   167.33 |    70.33 |
| Average response time | 2.46 sec | 0.36 sec |

### Improvements

- Accuracy increased by 13.33 percentage points.
- Input token usage decreased by approximately 66.5%.
- Output token usage decreased by approximately 58%.
- Average response time decreased by approximately 85.4%.

The improved chatbot uses retrieval, rule-based responses, and LLM responses. Some common answers are generated directly by Python, so the reported token usage represents the complete hybrid system.

These results are based on a small manually evaluated test set and do not guarantee accuracy for every possible customer question.

## What I Would Do With One More Week

- Expand the knowledge base with more customer questions.
- Build a larger and more diverse evaluation dataset.
- Improve semantic retrieval using embeddings.
- Add automated accuracy and relevance evaluation.
- Add a proper chatbot interface to the product page.
- Add order-status integration with a mock order database.
- Improve error handling and API cost monitoring.

## Technologies Used

- Python
- HTML
- CSS
- JavaScript
- JSON
- Groq LLM API
- Retrieval-Augmented Generation (RAG)
- Git and GitHub

## AI-Assisted Development

AI coding tools were used for development, debugging, and improvement. Their output was manually reviewed and tested.

See `AGENTS.md`, `AI_NOTES.md`, and the `ai-logs/` folder for development instructions, verification notes, and session logs.

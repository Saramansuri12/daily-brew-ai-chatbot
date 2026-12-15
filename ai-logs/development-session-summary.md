# AI Development Session Summary

## Project: Daily Brew

### Overview

I used AI coding assistance throughout the development of the Daily Brew project. AI helped me understand the assignment, plan the implementation, write code, debug issues, improve chatbot performance, and prepare project documentation.

I reviewed the generated code, tested its functionality, and made changes whenever the results were not correct.

## 1. Part A – Product Page Development

- Used AI assistance to plan a responsive coffee product page.
- Created a JSON-driven product template.
- Added Classic Cold Brew and Hazelnut Cold Brew products.
- Implemented product selection and an offer banner.
- Added offer start and expiry date configuration.
- Tested the page on mobile and desktop screen sizes.

## 2. Part B – AI Chatbot Development

- Used AI assistance to understand Retrieval-Augmented Generation (RAG).
- Created a knowledge base containing coffee products, storage, brewing, caffeine, orders, payments, and returns information.
- Implemented keyword-based retrieval using Python.
- Integrated the Groq API for LLM-generated answers.
- Developed baseline and improved chatbot implementations.

## 3. Debugging and Improvements

During testing, I identified and fixed several issues:

1. **Duplicate payment retrieval:** The chatbot initially retrieved general order information instead of duplicate payment information. I improved keyword matching and retrieval scoring.
2. **Hinglish language handling:** Some Hinglish questions received Devanagari responses. I added language detection and Roman Hinglish responses.
3. **Damaged product questions:** The chatbot sometimes retrieved unrelated information. I added dedicated damaged-product knowledge and improved retrieval matching.

## 4. Testing and Evaluation

- Created a set of 15 evaluation questions.
- Tested baseline and improved chatbot responses.
- Manually evaluated answer correctness using consistent scoring criteria.
- Compared input tokens, output tokens, and response time.
- Improved common answers using Python rule-based responses.
- Tested English and Hinglish questions to verify language handling.

### Final Results

| Metric                | Baseline | Improved |
| --------------------- | -------: | -------: |
| Correct Answers       |    13/15 |    15/15 |
| Accuracy              |   86.67% |     100% |
| Average Input Tokens  |   757.93 |   283.80 |
| Average Output Tokens |   167.33 |    70.53 |
| Average Response Time | 2.46 sec | 0.42 sec |

### Performance Improvements

- Accuracy increased by 13.33 percentage points.
- Input token usage decreased by approximately 62.56%.
- Output token usage decreased by approximately 57.85%.
- Average response time decreased by approximately 82.93%.

The improved chatbot uses a hybrid architecture combining retrieval, Python rule-based responses, and LLM-generated responses. Some common questions are answered directly without an LLM API call.

These results are based on a manually evaluated test set of 15 questions and do not guarantee accuracy for every possible customer query.

## 5. Independent Decision

I decided to use a hybrid approach combining keyword retrieval, Python rule-based answers, and LLM responses instead of relying entirely on the LLM.

This helped reduce unnecessary API calls, improve response speed, and keep common answers consistent.

## 6. Final Outcome

The project includes a responsive coffee product page and an AI-powered customer support chatbot.

AI assistance helped speed up development, but I independently reviewed the code, tested chatbot responses, identified problems, and verified the improvements before including them in the project.

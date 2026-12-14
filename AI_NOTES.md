# AI_NOTES.md

## How I Used AI

I used AI coding assistance during the development of the Daily Brew project to understand requirements, generate code, improve chatbot retrieval, debug issues, and prepare documentation.

I tested the generated code using different questions and checked whether the chatbot selected the correct knowledge and provided accurate answers.

## 1. Three Cases Where AI Was Wrong or Sub-optimal

### Case 1: Incorrect Knowledge Retrieval for Duplicate Payments

**Problem:**

When I tested the question:

"I was charged twice for my order."

The chatbot initially retrieved the general order information (`kb-004`) instead of the duplicate payment information.

**How I caught it:**

I checked the retrieved knowledge and noticed that it was not relevant to the customer's payment problem.

**How I fixed it:**

- Added related keywords such as `twice`, `charged`, `charge`, and `double`.
- Improved the retrieval scoring for duplicate payment questions.
- Added stronger matching for the duplicate payment knowledge entry (`kb-011`).
- Tested the question again.

### Case 2: Incorrect Language for Hinglish Answers

**Problem:**

For the question:

"Cold brew kitne din chalega after opening?"

The chatbot initially responded in Devanagari Hindi instead of Roman Hinglish.

**How I caught it:**

I manually checked the chatbot response and noticed that its language did not match the user's question.

**How I fixed it:**

- Added Hinglish word detection.
- Updated the response logic to generate Roman Hinglish answers.
- Tested Hinglish storage and brewing questions again.

### Case 3: Retrieval Was Not Specific Enough for Damaged Products

**Problem:**

When testing damaged coffee questions, the chatbot could retrieve general storage or brewing information instead of the relevant customer support instructions.

**How I caught it:**

I inspected the retrieved knowledge and noticed that the answer did not properly address the damaged-product issue.

**How I fixed it:**

- Added a dedicated knowledge entry for damaged, missing, and incorrect products (`kb-013`).
- Improved retrieval matching for damaged-product questions.
- Added instructions to ask for the order number and issue details.
- Added a safety instruction not to consume a product if it may be spoiled or damaged.

## 2. One Decision I Made Against AI's Suggestion

I decided to use a hybrid chatbot approach instead of depending entirely on LLM-generated answers.

Some common questions, such as cold brew storage and brewing instructions, are answered directly using Python rules.

**Why I made this decision:**

- Common answers become faster.
- The chatbot avoids unnecessary API calls.
- Token usage and API costs are reduced.
- Important instructions remain consistent.
- The LLM is still used for questions that need generated responses.

I made this decision after comparing the baseline and improved chatbot results.

## 3. How I Verified AI-Generated Work

I did not blindly accept AI-generated code.

I verified the project by:

- Testing different English and Hinglish questions.
- Checking retrieved knowledge entries.
- Comparing baseline and improved chatbot answers.
- Manually evaluating answer quality.
- Measuring token usage and response time.
- Checking that API keys were not included in source code.

## 4. Evaluation Results

| Metric                | Baseline | Improved |
| --------------------- | -------: | -------: |
| Accuracy              |   86.67% |     100% |
| Average input tokens  |   757.93 |   253.93 |
| Average output tokens |   167.33 |    70.33 |
| Average response time | 2.46 sec | 0.36 sec |

The evaluation was performed on a test set of 15 questions. The improved chatbot uses retrieval, rule-based responses, and LLM responses.

## Conclusion

AI helped me develop and improve the project, but testing and verification were important parts of my work. I checked incorrect retrieval results, corrected language handling, improved knowledge matching, and made independent design decisions based on testing.

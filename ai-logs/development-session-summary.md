# AI Development Session Summary // ai-session logs

## Project: Daily Brew

## understanding the requirements

I have a technical assignment to build a Daily Brew coffee product page and an AI-powered customer support chatbot.

First, understand the requirements and explain the assignment in simple terms. Break it into Part A (product page) and Part B (AI chatbot).

Suggest a suitable project structure and implementation plan.

## PART-A

Help me build a responsive coffee product page for Daily Brew using HTML, CSS, and JavaScript.

Requirements:

- Display Classic Cold Brew and Hazelnut Cold Brew.
- Store product information in a separate JSON file.
- Allow users to switch between products.
- Update product name, image, and price dynamically.
- Add a promotional banner controlled by configurable dates.
- Add an Add to Cart interaction.
- Make the design responsive for mobile devices.

## Reviewing frontend

Use clean, beginner-friendly code. Explain the purpose of each file.

Check whether product switching, JSON data loading, promotional banner date logic, Add to Cart interaction, and mobile responsiveness work correctly.

## PART-B

I want to build an AI-powered customer support chatbot for Daily Brew using Python and the Groq API.

The chatbot should answer questions about:

- Products
- Brewing instructions
- Coffee storage
- Caffeine content
- Orders and delivery
- Refunds and complaints

It should support English, Hindi, and Hinglish.

Suggest a simple architecture and explain how the knowledge base should be organized.

Help me create a structured knowledge base for my Daily Brew chatbot.

Create separate knowledge files for storage, brewing, caffeine, products, orders, delivery, refunds, returns, and customer complaints.

Use clear and factual information. Do not invent company policies or make unsupported refund promises.

Organize the files so that a Python retrieval system can search them.

## RAG

Help me implement a simple retrieval system in Python for my Daily Brew chatbot.

Requirements:

- Load knowledge files from the kb folder.
- Accept a customer's question.
- Identify relevant knowledge using keyword matching.
- Return the most relevant knowledge.
- Handle questions written in different ways.
- Avoid returning unrelated knowledge.

Explain the retrieval logic.

## Fixing Hinglish

My chatbot sometimes responds in Devanagari Hindi even when the customer asks a question in Roman Hinglish.

For example:

User: Cold brew kitne din chalega after opening?

Expected: Ek baar open karne ke baad, cold brew ko refrigerator mein 2-6°C par rakhein aur 7 days ke andar finish kar lein.

Analyze the language detection and prompt logic. Fix the issue so that the chatbot follows the user's language and writing style.

## Testing & Evaluation

I have two chatbot versions: a baseline version and an improved retrieval-based version.

Help me compare them using the same set of questions.

Measure:

- Input tokens
- Output tokens
- Average response time

Calculate percentage reductions and present the results clearly.

Make sure the comparison uses the same questions for both systems.

Help me create a manual evaluation system for my baseline and improved chatbot responses.

Use a consistent scoring rule:
1 = factually correct, relevant, and sufficiently complete.
0 = incorrect, misleading, irrelevant, or missing essential information.

Compare both versions using the same 15 questions. Calculate accuracy percentages and explain the limitations of evaluating on a small test set.

Do not manipulate the scores to achieve a target accuracy.

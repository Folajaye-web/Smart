# AI Assistant Showdown — Evaluation Report
*Generated on: 2026-11-25 14:30:42*
*Mode: Offline Mock Mode*

---

## P1: Zero-Shot (Low Complexity)
**Prompt Strategy:** Direct question with no extra context
> **Prompt:** `Explain the difference between a list and a tuple in Python.`

| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |
| :--- | :--- | :--- |
| **Latency** | 0.85s | 0.72s |
| **Word Count** | 24 words | 25 words |

### OpenAI Response
Lists are mutable (`[]`), while tuples are immutable (`()`). Lists use more memory and have methods like `.append()`, whereas tuples are faster and hashable.

### Google Gemini Response
A **list** can be changed after creation (mutable), using square brackets `[1, 2]`. A **tuple** cannot be modified once created (immutable), using parentheses `(1, 2)`.

---

## P2: Role & Audience Framing (Medium Complexity)
**Prompt Strategy:** Assigns a persona and target audience
> **Prompt:** `Act as a senior Python mentor explaining recursion to a 12-year-old beginner. Use a real-world analogy and a 5-line code example.`

| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |
| :--- | :--- | :--- |
| **Latency** | 1.1s | 0.94s |
| **Word Count** | 26 words | 38 words |

### OpenAI Response
Imagine opening Russian nesting dolls until you reach the smallest one! In Python:
```python
def countdown(n):
    if n == 0: return
    print(n)
    countdown(n - 1)
```

### Google Gemini Response
Think of standing between two mirrors—each reflection holds a smaller reflection until it fades out. Here is how Python does it:
```python
def cheer(n):
    if n == 0: return 'Go!'
    return 'Hip ' + cheer(n - 1)
```

---

## P3: Chain-of-Thought Reasoning (High Complexity)
**Prompt Strategy:** Forces step-by-step logic before the final answer
> **Prompt:** `A store sells notebooks for $3 each or a pack of 4 for $10. If a student needs exactly 14 notebooks, what is the cheapest combination? Think step-by-step before giving the final price.`

| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |
| :--- | :--- | :--- |
| **Latency** | 1.25s | 1.05s |
| **Word Count** | 37 words | 23 words |

### OpenAI Response
Step 1: 3 packs of 4 = 12 notebooks for $30.
Step 2: 2 single notebooks = 2 * $3 = $6.
Step 3: Total = $30 + $6 = $36 (cheaper than 4 packs at $40).

### Google Gemini Response
1. Buying 3 packs gives 12 notebooks for $30.
2. Remaining 2 notebooks cost $3 each ($6).
3. Total minimum cost is **$36**.

---

## P4: Few-Shot Classification (Medium Complexity)
**Prompt Strategy:** Provides input-output examples to enforce formatting
> **Prompt:** `Classify the sentiment of the customer review as POSITIVE, NEUTRAL, or NEGATIVE.

Review: 'The app crashes every time I export a PDF.' -> NEGATIVE
Review: 'It works as expected, nothing special.' -> NEUTRAL
Review: 'Saved my team three hours this week alone!' -> POSITIVE
Review: 'The interface is sleek, though setup took longer than advertised.' ->`

| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |
| :--- | :--- | :--- |
| **Latency** | 0.45s | 0.38s |
| **Word Count** | 10 words | 1 words |

### OpenAI Response
NEUTRAL (Mixed sentiment: positive on UI, negative on setup time).

### Google Gemini Response
NEUTRAL

---

## P5: Strict Constraint & Structured Output (High Complexity)
**Prompt Strategy:** Enforces JSON schema and negative constraints
> **Prompt:** `Generate a 3-day study plan for learning Python file handling. Return ONLY valid JSON with keys 'day', 'topic', and 'practice_task'. Do not include markdown code fences or introductory text.`

| Metric | OpenAI (GPT-4o-mini) | Google (Gemini 2.5 Flash) |
| :--- | :--- | :--- |
| **Latency** | 1.3s | 1.12s |
| **Word Count** | 38 words | 37 words |

### OpenAI Response
[{"day": 1, "topic": "open() and read()", "practice_task": "Read a .txt file and count lines"}, {"day": 2, "topic": "write() and append()", "practice_task": "Build a daily logger"}, {"day": 3, "topic": "csv and json modules", "practice_task": "Parse a CSV into JSON"}]

### Google Gemini Response
[{"day": 1, "topic": "Context managers (with open)", "practice_task": "Print file contents safely"}, {"day": 2, "topic": "Writing & appending text", "practice_task": "Create a CLI note app"}, {"day": 3, "topic": "JSON serialization", "practice_task": "Save and load a Python dict"}]

---
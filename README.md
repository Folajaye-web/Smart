# PY-SECTION 6 MISSION: AI Assistant Showdown

**Comparing AI tools and the impact of prompt engineering — A practical comparison of Google Gemini and Claude**

Presented by **Team 10** (`mission-55-team-10-py-section-6-mission-ai-assistant-showdown`):
* **Nathaniel Alfred** — Project Lead (Timeline coordination, sprint planning, and repository management)
* **Daniel Adeyemi** — AI Tool Specialist (Account setup, troubleshooting access issues, and environment configuration)
* **Gbenga Afolabi** — Prompt Engineer (Crafted and refined prompts across complexity levels and styles)
* **Victory Itedjere** — Data Analyst (Analyzed results, compared responses, and assessed prompt strategy effectiveness)
* **Oluwatosin Adenola** — Content Creator (Compiled findings and developed the final presentation deck)

---

## 01 / Overview
The **AI Assistant Showdown** is a team experiment designed to understand how different AI tools respond to prompts and how instruction quality shapes their output.
* **The Experiment:** Compare two AI assistants on the same practical writing task.
* **The Focus:** Observe differences in response quality, communication style, and instruction-following.
* **The Purpose:** Learn how to write better prompts and evaluate AI-generated content critically.

> *Core Principle: AI is a collaborator—not a substitute for human judgment.*

---

## 02 / Objectives
1. **Compare AI Tools:** Examine how different assistants respond to a shared task.
2. **Test Prompt Quality:** Explore how clear instructions influence output.
3. **Evaluate Responses:** Assess accuracy, clarity, tone, and instruction adherence.
4. **Identify Limitations:** Notice missing details, unexpected additions, and uncertainty.
5. **Build AI Literacy:** Develop better habits for using and checking AI output.

---

## 03 / AI Assistants Selected
Two generative AI tools were evaluated on the **FreshBox customer communication task**:
* **Google Gemini:** A generative AI assistant used to draft a customer-facing price-change email.
  * *Observed style:* Warm, reassuring, and explanatory.
* **Claude (Anthropic):** An AI assistant used to draft the same FreshBox customer email.
  * *Observed style:* Direct, concise, and customer-focused.

---

## 04 / Experiment 1: FreshBox Price-Increase Email
Both assistants were asked to draft a customer communication email for **FreshBox** (a weekly meal-kit subscription service) announcing a subscription price change.

* **Old Price:** `$59.99 / week`
* **New Price:** `$64.99 / week` (`+$5.00 / week`)
* **Effective Date:** January 6, 2027
* **Cost Pressure:** Ingredients `+12%`, Delivery `+8%`
* **Customer Benefit & Options:** Four additional deliveries at the old price; customers may pause or cancel.

### Prompt Design Verification
Visible screenshot evidence was audited to verify whether both tools received identical instructions:

| Prompt Requirement | Gemini Screenshot | Claude Screenshot |
| :--- | :--- | :--- |
| Write a customer email | Visible | Visible |
| Mention FreshBox and prices | Visible | Visible |
| Include effective date | Visible | Visible |
| Explain the reason | Visible | Visible |
| Clear subject line | Not visible | Visible |
| Pause / cancel instruction | Not visible | Visible |
| Friendly, professional tone | Not visible | Visible |
| Under 200 words | Not visible | Visible |

> **Fairness Note:** Gemini's prompt was collapsed in the supplied screenshot and may contain additional instructions. We cannot conclude the prompts differed until the full text is verified.

---

## 05 / Results & Side-by-Side Comparison

### Summary of Generated Outputs
* **Google Gemini:**
  * **Subject:** *"Upcoming update to your FreshBox Standard Plan pricing"*
  * Clearly stated old and new prices and the effective date.
  * Explained rising ingredient and delivery costs.
  * Reassured customers, described account options, and included customer support plus a skip-week detail.
* **Claude:**
  * **Subject:** *"An update to your FreshBox Standard Plan price"*
  * Clearly stated the old and new prices.
  * Explained the increase and its business reasons, and clarified that earlier deliveries keep the old price.
  * *Note:* Full email closing and word count were cut off in the supplied screenshot.

### Side-by-Side Comparison

| Area | Google Gemini | Claude |
| :--- | :--- | :--- |
| **Communication style** | Warm and reassuring | Direct and professional |
| **Price information** | Included | Included |
| **Reason for increase** | Included | Included |
| **Customer options** | Several visible | Not fully verified |
| **Additional detail** | Skip-week option | Old-price timing clarification |
| **Completeness** | Visible output described | Screenshot cuts off |

> **Key Observation:** Gemini emphasizes reassurance; Claude communicates the price change more directly.

---

## 06 / Findings: Strengths & Points to Investigate
A balanced comparison separates what the visible evidence shows from what remains unknown:

* **Google Gemini**
  * **Strengths:** Warm, reassuring customer communication; detailed explanation and practical account options.
  * **Investigate:** Whether every prompt instruction was followed, and whether the skip-week detail was authorized by the prompt.
* **Claude**
  * **Strengths:** Direct and concise price communication; useful clarification about old-price deliveries.
  * **Investigate:** Whether all customer options were included, plus full email closing and word count.

*Neither tool can be declared superior from incomplete evidence.*

---

## 07 / Evaluation Framework & Scorecard
Each AI tool is scored using the same four criteria on a **1–5 scale** (`1 = Very poor`, `2 = Poor`, `3 = Average`, `4 = Very good`, `5 = Excellent`; max **20 points** per tool, per prompt):

1. **Instruction Adherence:** Did it follow all requirements and restrictions?
2. **Accuracy & Reasoning:** Were facts, dates, and explanations correct?
3. **Clarity & Tone:** Was the response clear and appropriate for customers?
4. **Consistency / Surprises:** Did it contradict itself or add unsupported details?

### Experiment 1 Working Scorecard
*(To be finalized once full prompts and outputs are verified)*

| Criterion | Google Gemini | Claude |
| :--- | :--- | :--- |
| **Instruction adherence** | Pending | Pending |
| **Accuracy & reasoning** | Pending | Pending |
| **Clarity & tone** | Pending | Pending |
| **Consistency / surprises** | Pending | Pending |
| **TOTAL / 20** | — | — |
| **AVERAGE / 5** | — | — |

---

## 08 / Key Learnings & Conclusion
1. **Different tools, different styles:** The same task can produce distinct communication approaches.
2. **Prompt quality matters:** Clear instructions help define the expected output.
3. **Check extra details:** Useful-sounding additions (such as skip-week policies) must still be verified against the prompt.
4. **Evidence before ranking:** Incomplete prompts or outputs make conclusions unreliable.
5. **Human judgment matters:** Always review, verify, and edit AI-generated content before using it.

> **Takeaway:** A convincing response is not automatically a correct response. Use clear prompts, compare fairly, verify the details, and keep human judgment in the loop.

---

## 09 / Repository Setup & Running the Benchmark Script
1. **Clone the repository:**
   ```bash
   git clone [https://git.learn2earn.ng/zealousgoldmind37/mission-55-team-10-py-section-6-mission-ai-assistant-showdown](https://git.learn2earn.ng/zealousgoldmind37/mission-55-team-10-py-section-6-mission-ai-assistant-showdown)
   cd mission-55-team-10-py-section-6-mission-ai-assistant-showdown
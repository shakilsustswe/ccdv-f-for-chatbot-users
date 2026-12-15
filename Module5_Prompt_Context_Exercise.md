# Module 5 Exercise – Prompt & Context Engineering

**Time:** about 60 minutes. **Needs:** Claude chat (the app you already use). **No API key, no code.**
**Tip:** start a **new chat for every test** so earlier messages do not influence the result.
**Exam weight:** about 11% (Prompt and Context Engineering).

Scenario for all parts: you work for an online shop and want Claude to triage customer complaints.

Use these three sample complaints (invented for practice):

- **C1:** "My order 4821 arrived 9 days late and the box was crushed. I want a refund."
- **C2:** "App keeps crashing when I upload photos bigger than 5MB. Support hasn't answered in 3 days."
- **C3:** "Love the shoes, but the color looks a bit different from the website."

---

## Part 1 – Vague vs clear (10 min)

**Test A (vague):**
```
Summarize this complaint: <paste C2>
```

**Test B (clear, six ingredients):**
```
Role: You are a support analyst for an online shop.
Task: Summarize the complaint in one sentence and rate severity as low, medium or high.
Context: High severity means data loss, crashes or no reply for over 48 hours.
Constraints: Do not invent facts. Maximum 30 words.
Format: SUMMARY: ... | SEVERITY: ...

<complaint>
<paste C2>
</complaint>
```

Compare A and B. Write down: which has a predictable format? Which could you parse with code?

**Question:** Which of the six ingredients (role, task, context, constraints, format, examples) changed the result most?

---

## Part 2 – Few-shot examples (10 min)

Take Test B, but add two examples **before** the complaint:

```
<example>
<complaint>Love the app but the button color is ugly.</complaint>
SUMMARY: Customer dislikes the button color. | SEVERITY: low
</example>
<example>
<complaint>I was charged twice and nobody replied for a week.</complaint>
SUMMARY: Duplicate charge with no reply for a week. | SEVERITY: high
</example>
```

Run it on C1, C2 and C3 (one new chat each).

Check: is the format identical every time? Is the severity sensible?

**Try breaking it:** make both examples very similar to each other. Does the output start to copy them too closely?

**Question:** How many examples are usually enough, and why should they be varied?

---

## Part 3 – XML tags and long documents (10 min)

Paste **all three** complaints into one message **without** tags and ask:
```
Which one is most urgent and why?
```
Then repeat with tags:
```
<complaints>
  <complaint id="C1">...</complaint>
  <complaint id="C2">...</complaint>
  <complaint id="C3">...</complaint>
</complaints>

First quote the sentence from each complaint that shows its urgency inside <quotes> tags.
Then answer inside <answer> tags: which complaint is most urgent and why?
```

Check: is the second answer easier to extract and to check? Did the quoting step keep it grounded?

**Question:** Why put long documents first and the question last?

---

## Part 4 – Reducing made-up answers (10 min)

Using the tagged complaints, ask a question the text cannot answer:
```
What is the customer's phone number in C1?
```
Run it twice:
1. Plain.
2. With this added: `Answer only from the complaints. If the answer is not in them, reply exactly: "Not in the provided text."`

Check: did the second version stay honest?

**Question:** Name two prompt techniques that reduce hallucination.

---

## Part 5 – Context management (10 min)

1. In one chat, hold a long conversation about planning a product launch (at least 15 messages). Decide things like the date, budget and owners.
2. Ask: `Summarize only the decisions made so far, as a bullet list, under 120 words.`
3. Open a **new chat** and paste just that summary, then ask follow-up questions.

Check: can the new chat continue the work with only the summary?

**Question:** Why is a short summary better than pasting the whole old conversation? What does a subagent do for the same reason?

---

## Score yourself (5 min)
| Test | What good looks like |
|---|---|
| Part 1 | Clear prompt gives a stable, parsable format |
| Part 2 | Examples fix the format across all three complaints |
| Part 3 | Tags and quote-first make the answer checkable |
| Part 4 | The model says it does not know instead of inventing |
| Part 5 | A short summary carries the key state to a fresh chat |

## Exam-style questions (answers below)
1. A bot must always speak formally and refuse off-topic requests. Where do those rules belong?
   A) Every user message  B) The system prompt  C) `max_tokens`  D) Temperature
2. Output format changes from call to call despite a written format instruction. Best fix?
   A) Raise temperature  B) Add 2–3 examples in the exact format  C) Shout the instruction  D) Remove it
3. A very long session loses early details. Best approach?
   A) Keep appending  B) Summarize old turns and keep only what is needed  C) Use a smaller model  D) Increase temperature
4. A big file search floods the main chat with irrelevant output. Best design?
   A) Subagent that returns only a summary  B) Paste more files  C) Lower max_tokens  D) Ask Claude to ignore it

**Answers:** 1-B, 2-B, 3-B, 4-A.

## Optional with an API key
Lab 5 in my trainer runs the three prompt styles through the API and prints the results side by side.

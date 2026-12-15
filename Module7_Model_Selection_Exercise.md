# Module 7 Exercise – Model Selection & Optimization

**Time:** about 60–75 minutes. **Needs:** my trainer (Module 7 → "Try it" cost calculator), Claude chat, pen and paper. **No API key needed** (the last part is optional with a key).
**Exam weight:** about 17% – one of the heaviest domains, so do this one properly.
**Note:** prices and model names change. For real numbers, always check the official pricing page. The calculator in my trainer uses illustrative units only.

---

## Part 1 – Choose the tier (15 min)

For each scenario pick **Small (Haiku-class)**, **Mid (Sonnet-class)** or **Large (Opus-class)**, and write one reason. Think: how hard is the task, how many calls, how fast must it be?

| # | Scenario | Your choice | Reason |
|---|---|---|---|
| 1 | Label 5 million product reviews as positive, negative or neutral | | |
| 2 | Customer chat assistant for a typical e-commerce site | | |
| 3 | Route incoming emails into 6 categories in under a second | | |
| 4 | Hard multi-step research task where quality matters more than cost | | |
| 5 | Everyday coding assistant inside the team's IDE | | |
| 6 | Extract invoice fields from 200,000 simple invoices | | |

**Suggested answers (check yourself after you write yours):** 1 Small, 2 Mid, 3 Small, 4 Large, 5 Mid, 6 Small.

**Rule to remember:** choose the cheapest tier that passes your evaluation. Confirm with a test set, not with a guess.

---

## Part 2 – Feel the cost (15 min)

Open my trainer → Module 7 → **Try it**. Set the starting values (10,000 requests, 20,000 input tokens, 300 output tokens, Mid tier). Record the baseline.

Then change **one thing at a time** and fill the table:

| Change | Cost units | Saving |
|---|---|---|
| Baseline (Mid, no tricks) | | – |
| Switch to Small tier | | |
| Tick "Cache the repeated prompt" | | |
| Tick "Use Batch API" | | |
| Cache + Batch + Small together | | |
| Large tier, no tricks | | |

**Questions:**
1. Which single change saved the most?
2. Why can you not use Batch for a live chat screen?
3. Output tokens are priced higher than input tokens. When does that matter most?

---

## Part 3 – Caching on paper (10 min)

A request is built in this order: **tools → system prompt → messages**. The cache works only if the beginning matches **exactly**.

For each change decide: **HIT** (prefix still cached) or **MISS**?

| # | Change since the last request | Hit or miss? |
|---|---|---|
| 1 | Only the user's question changed (it comes after the cached part) | |
| 2 | A new tool was added at the **front** of the tool list | |
| 3 | A new tool was added at the **end** of the tool list, and the only cache breakpoint is after the system prompt | |
| 4 | One word changed at the start of the system prompt | |
| 5 | Today's date was inserted at the **top** of the system prompt | |

Then fix the design in #5: where should the date go?

**Suggested answers:** 1 hit, 2 miss, 3 miss (tools are part of the cached prefix, so any tool change invalidates everything cached after it; add or change tools rarely), 4 miss, 5 miss; put changing data (like the date) **after** the cached part.

**Rule:** unchanging content first, changing content last.

---

## Part 4 – Real-time or batch? (5 min)

Mark each **Real-time** or **Batch**:

| Scenario | Answer |
|---|---|
| Live support chat | |
| Summarize 100,000 old tickets overnight | |
| Autocomplete as the user types | |
| Weekly classification of all new feedback | |
| Run a 2,000-case evaluation before a release | |

**Suggested answers:** Real-time, Batch, Real-time, Batch, Batch.

**Batch reminders:** results may come back in any order (match by `custom_id`), it can take up to 24 hours, and some requests may fail and need resending.

---

## Part 5 – Token control in Claude chat (10 min)

1. In a new chat ask: `Explain what an API is.` Note the length.
2. In another new chat ask: `Explain what an API is in two sentences.` Compare.
3. Ask for structured output: `Return JSON only: {"definition": "...", "example": "..."}`.

**Questions:** Which saves the most output tokens? Why does limiting `max_tokens` not replace asking for a shorter answer? (It only cuts the reply off; it does not make it complete.)

---

## Part 6 – Write a migration plan (10 min)

Your service runs on a pinned model. A newer model is released, with a different tokenizer and changed defaults. Write a plan in 6 lines. A good plan includes:

1. Keep the old pinned model running.
2. Run the existing evaluation suite on the new model with the **same prompt**.
3. Compare results and review the differences, including exact output fields.
4. Re-measure token usage and cost, since the tokenizer differs.
5. Set parameters explicitly instead of relying on defaults.
6. Roll out gradually with monitoring, and keep the ability to roll back.

---

## Exam-style questions (answers below)
1. High-volume simple classification where cost and latency matter. Best tier?
   A) Smallest/fastest  B) Largest  C) Always Opus  D) None
2. The same 20,000-token handbook is sent with every request. Biggest saving?
   A) Prompt caching  B) Higher temperature  C) Bigger model  D) Longer max_tokens
3. 100,000 documents to summarize overnight, nobody waiting. Best?
   A) Batch API  B) Real-time streaming  C) Opus for each call  D) Manual work
4. Which usually does NOT reduce cost?
   A) Caching  B) Batch  C) Resending the whole history unchanged every turn  D) Routing easy tasks to a small model
5. Temperature 0 is set. Are outputs guaranteed to be identical?
   A) Yes  B) No – still design for variation, with validation and evals

**Answers:** 1-A, 2-A, 3-A, 4-C, 5-B.

## Check yourself
- I can choose a tier and justify it with cost, latency and task difficulty.
- I can explain why unchanging content goes first for caching.
- I can say when Batch is and is not suitable.
- I can list three ways to control tokens.
- I can outline a safe model migration.

## Optional with an API key
Lab 7 in my trainer sends the same long prefix twice and prints `cache_creation_input_tokens` and `cache_read_input_tokens`, so you can see a real cache hit.

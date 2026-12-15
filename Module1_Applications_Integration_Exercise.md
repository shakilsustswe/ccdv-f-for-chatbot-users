# Module 1 Exercise – Applications & Integration

**Time:** about 75–90 minutes. **Needs:** pen and paper, Python (for Part 5). **No API key needed** – Part 5 uses a fake API on your own computer. An optional real-API step is at the end.
**Exam weight:** about 33% – the biggest domain. Take your time, and redo the parts you get wrong.
**Note:** model names and exact field details change. Check the official docs for the current format.

---

## Part 1 – Fix the broken request (10 min)

This request is invalid in **four** ways. Find them all.

```json
{
  "model": "claude-sonnet-5-5",
  "messages": [
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "Where is my order?"},
    {"role": "system", "content": "You are a polite support agent."}
  ]
}
```

**Answers:**
1. `max_tokens` is missing (required).
2. `system` is inside `messages`; it must be a **top-level** field.
3. The first message must be from the `user`.
4. `"role": "system"` is not a valid message role.

Rewrite it correctly in your notebook.

**Corrected version (check yours against this):**
```json
{
  "model": "claude-sonnet-5-5",
  "max_tokens": 1024,
  "system": "You are a polite support agent.",
  "messages": [
    {"role": "user", "content": "Where is my order?"}
  ]
}
```

---

## Part 2 – The API is stateless (10 min)

A user chats with your bot:

1. User: "My name is Sato."
2. Claude: "Nice to meet you, Sato!"
3. User: "What is my name?"

**Task:** write the exact `messages` list your code must send for turn 3. Then answer:
1. What would happen if you sent only the last question?
2. What happens to cost as the conversation grows? What can you do about it? (Summarize or trim old turns.)

**Answer for the list:**
```json
[
  {"role": "user", "content": "My name is Sato."},
  {"role": "assistant", "content": "Nice to meet you, Sato!"},
  {"role": "user", "content": "What is my name?"}
]
```

---

## Part 3 – Read the response (10 min)

For each response summary below, write what it means and what your app should do.

| # | `stop_reason` | Extra clue | Meaning | What to do |
|---|---|---|---|---|
| 1 | `end_turn` | Text looks complete | | |
| 2 | `max_tokens` | JSON ends mid-field | | |
| 3 | `tool_use` | A `tool_use` block is present | | |
| 4 | `stop_sequence` | You set the stop text `END` | | |

**Answers:** 1 finished naturally, use it. 2 cut off, raise `max_tokens`, ask for shorter output, or continue; do not parse the broken JSON. 3 Claude wants a tool; run it and send back a `tool_result`. 4 stopped at your stop string, as expected.

**Why is `content[0].text` risky?** (`content` is a list of blocks; the first may be a tool call or a thinking block. Check each block's `type`.)

---

## Part 4 – Error triage (10 min)

For each failure choose: **Fix the request** or **Retry with backoff**. Write one reason.

| # | Failure | Your choice |
|---|---|---|
| 1 | 400 `invalid_request_error`: roles must alternate | |
| 2 | 429 `rate_limit_error` during a traffic spike | |
| 3 | 401 `authentication_error`: invalid API key | |
| 4 | 529 `overloaded_error` | |
| 5 | 500 `api_error` | |
| 6 | 404 `not_found_error`: misspelled model name | |
| 7 | Network timeout | |
| 8 | 413 `request_too_large` | |

**Answers:** 1 Fix, 2 Retry, 3 Fix (check the key), 4 Retry, 5 Retry (a few times), 6 Fix, 7 Retry, 8 Fix (shrink the input).

**Good retry rules** (write them from memory, then check):
- Retry only temporary failures.
- Wait longer each time (exponential backoff) with a little random jitter.
- Honor the `retry-after` header on 429.
- Cap attempts and total time.
- Do not duplicate the SDK's built-in retries.
- Log the request ID. Prepare a fallback.

---

## Part 5 – Offline retry simulator (20 min)

Save as `retry_sim.py` and run `python retry_sim.py`. It simulates an API that is busy for the first two calls.

```python
import random
import time

class RateLimit(Exception):      # like HTTP 429
    pass

class Overloaded(Exception):     # like HTTP 529
    pass

class BadRequest(Exception):     # like HTTP 400
    pass

calls = {"n": 0}

def fake_call(prompt):
    calls["n"] += 1
    if not prompt:
        raise BadRequest("empty prompt")
    if calls["n"] <= 2:
        raise RateLimit("429 slow down")
    return {"stop_reason": "end_turn", "text": "Hello!"}

def with_retry(fn, *args, max_attempts=4):
    for attempt in range(max_attempts):
        try:
            return fn(*args)
        except (RateLimit, Overloaded) as e:
            wait = 0.05 * (2 ** attempt) + random.random() * 0.02   # tiny waits so it runs fast
            print(f"attempt {attempt + 1} failed ({e}); waiting {wait:.2f}s")
            time.sleep(wait)
        except BadRequest:
            print("bad request - not retrying")
            raise
    raise RuntimeError("gave up after max attempts")

print(with_retry(fake_call, "Hi"))
print("total calls:", calls["n"])
```

**Experiments (write what you see):**
1. Run it as is. How many calls were made?
2. Change `calls["n"] <= 2` to `<= 5`. What happens now?
3. Call `with_retry(fake_call, "")`. How many attempts happen? Why only one?
4. Set `max_attempts=1`. Why is a cap important?
5. Remove the `random.random()` jitter. In real systems, why does jitter help? (Many clients retrying at the same moment make congestion worse.)

---

## Part 6 – Reliable JSON (10 min)

Goal: your code needs `{"category": "billing" | "tech" | "sales", "confidence": 0-1}` every time.

Rank these methods from **most to least reliable**:
- A) Ask "please reply in JSON" in the prompt and parse with a regex.
- B) Define a tool whose `input_schema` is the output shape, force it with `tool_choice`, and validate the result.
- C) Lower the temperature to 0 and hope.

**Answer:** B, then A, then C. Even B needs validation, and a failed validation should re-request with the error attached.

**Write the schema** for the tool (try it yourself first):
```json
{
  "name": "record_category",
  "description": "Record the category of a support message and how confident you are.",
  "input_schema": {
    "type": "object",
    "properties": {
      "category": {"type": "string", "enum": ["billing", "tech", "sales"]},
      "confidence": {"type": "number", "minimum": 0, "maximum": 1}
    },
    "required": ["category", "confidence"]
  }
}
```

---

## Part 7 – Context arithmetic (5 min)

A model has a 200,000-token context window. Input and output share it.

1. Input is 190,000 tokens and `max_tokens` is 20,000. Will it fit?
2. What is the largest `max_tokens` you can ask for with a 190,000-token input?

**Answers:** 1 No, the total (210,000) exceeds the window. 2 About 10,000 or less.

---

## Part 8 – Streaming (5 min)

Answer in one line each:
1. What is the main benefit of streaming in a chat UI?
2. Does streaming reduce cost?
3. What should your app do if an error occurs midway through a stream?

**Answers:** 1 users see text sooner (better perceived speed, and it avoids timeouts on long outputs). 2 No. 3 Decide in advance how to handle the partial text, for example show it with a notice or retry.

---

## Exam-style questions (answers below)
1. Your app gets HTTP 429 during a spike. Best response?
   A) Retry immediately in a loop  B) Retry with backoff and jitter, honoring retry-after  C) Rotate API keys  D) Give up permanently
2. You need JSON with a fixed schema. Most reliable?
   A) "Please reply in JSON"  B) A tool with a JSON schema, forced with `tool_choice`, plus validation  C) Temperature 0 only  D) More `max_tokens`
3. HTTP 400 because messages are malformed. Should you retry?
   A) Yes, with backoff  B) No, fix the request  C) Yes, with a smaller model  D) Wait 24 hours
4. `stop_reason` is `max_tokens`. What happened?
   A) Finished naturally  B) Output was cut off at your limit  C) Claude wants a tool  D) Request refused
5. Select TWO failures worth retrying with backoff.
   A) 429  B) 400  C) 529  D) 401
6. Where does the `system` prompt go?
   A) As a message with role system  B) As a top-level field of the request  C) Inside the last user message only  D) In `max_tokens`

**Answers:** 1-B, 2-B, 3-B, 4-B, 5-A and C, 6-B.

## Check yourself
- I can name the required request fields and where `system` goes.
- I can explain why the API is stateless and what that costs.
- I can read `stop_reason` and say what to do for each value.
- I can sort errors into retry versus fix and describe good retry rules.
- I can describe the most reliable way to get structured JSON.
- I can explain that input and output share the context window.

## Optional with an API key
Lab 1 in my trainer calls the real API, prints `stop_reason` and token usage, retries on temporary errors, and streams a reply. If an import or class name errors, the SDK major version has changed (Oct 2026). Run `pip show anthropic`, check the migration notes, or paste the error to me.

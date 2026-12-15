# Module 3 – Agents & Workflows (overview + exercise)

**Time:** about 75–90 minutes. **Needs:** pen and paper, Python (Parts 3 and 4). **No API key needed** – the scripts use fake logic on your own computer.
**Exam weight:** about 15%. It builds on Module 2 (tool loop), so finish that first.

---

## Quick overview (read first, 10 min)

**Workflow:** a fixed path in **your code** that calls Claude at set steps. Predictable, cheaper, easier to test.
**Agent:** **Claude decides** the next step in a loop, using tools. Flexible, but less predictable and more costly.
**Principle:** start with the simplest design that works. One call if possible, then a workflow, then an agent only if the steps cannot be known in advance.

**Five workflow patterns**
| Pattern | Idea | Example |
|---|---|---|
| Prompt chaining | Fixed steps in order, each uses the last output | Draft → proofread → translate |
| Routing | Classify, then send to a specialist path | Billing, tech and sales emails use different prompts |
| Parallelization | Independent work at the same time, then merge (sectioning or voting) | Security, style and performance reviews of one diff |
| Orchestrator-workers | A lead splits the job and delegates; the split is not known in advance | A change touching an unknown number of files |
| Evaluator-optimizer | One generates, one critiques, repeat until good | Rewrite copy until a critic scores it 8 or more |

**Agent loop:** goal → think → use a tool → see the result → done? If not, repeat.
**Must have:** a stop condition, limits (max steps, tokens, time or money), error handling, a progress record, least-privilege tools, and a human check for risky actions.

**Context management for long agent runs:** delete stale tool results, summarize, use external memory, fetch only what's needed, and use **subagents** (separate context, return a summary).
**Agent SDK:** the same engine Claude Code uses, so you do not rebuild the loop, permissions and context handling. Bound it with max turns and a max budget, and check which limit ended the run.
**Hosting:** a managed deployment trades some control for a faster, lower-overhead path to production. Agent frameworks give ready-made loops and state, but do not remove the need to evaluate.

---

## Part 1 – Workflow or agent? (10 min)

Choose **Single call**, **Workflow** or **Agent** and say why:

| # | Task | Your choice |
|---|---|---|
| 1 | Turn one paragraph into a title | |
| 2 | Every email: classify → look up the account → draft a reply from a template (same steps every time) | |
| 3 | "Find and fix this bug somewhere in the repo" | |
| 4 | Summarize each of 12 chapters, then combine | |
| 5 | Research a topic, deciding which sources to open next | |

**Suggested answers:** 1 single call, 2 workflow, 3 agent, 4 workflow (parallelization), 5 agent.

---

## Part 2 – Match the pattern (10 min)

Choose from: prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer.

1. Translate a document, proofread it, then format it.
2. Send each customer message to a specialist prompt depending on its topic.
3. Run three independent reviews of the same code at the same time and merge the findings.
4. A lead model splits a coding task into sub-tasks it could not predict and gives them to helpers.
5. Write copy, a critic scores it, rewrite until the score is high enough.

**Answers:** 1 chaining, 2 routing, 3 parallelization, 4 orchestrator-workers, 5 evaluator-optimizer.

---

## Part 3 – Routing workflow simulator (15 min)

Save as `route_sim.py` and run it. A fake classifier plays the "Claude" step.

```python
def classify(text):
    t = text.lower()
    if "charged" in t or "refund" in t:
        return "billing"
    if "crash" in t or "error" in t:
        return "tech"
    if "price" in t or "buy" in t:
        return "sales"
    return "unknown"


HANDLERS = {
    "billing": lambda m: "[billing prompt] Handling: " + m,
    "tech": lambda m: "[tech prompt] Troubleshooting: " + m,
    "sales": lambda m: "[sales prompt] Quote request: " + m,
}


def route(message):
    category = classify(message)
    if category in HANDLERS:
        return category, HANDLERS[category](message)
    return category, "Sent to a human agent."


tests = [
    "I was charged twice for my plan",
    "The app crashes when I upload a photo",
    "What is the price for 50 seats?",
    "Do you have an office in Osaka?",
]
for m in tests:
    print(route(m))
```

**Experiments:**
1. Add a message that matches two categories (for example "I was charged and the app crashed"). Which wins? What does that tell you about real routing? (Order and ambiguity matter. Use a model or a confidence score.)
2. What happens to the unmatched message? Why is a human fallback a good design?
3. Name two advantages of routing over one giant prompt. (Each path can use a focused prompt and a cheaper or stronger model; each path is easier to test.)

---

## Part 4 – Agent loop with limits (20 min)

Save as `agent_sim.py`. A fake agent decides actions and the loop enforces limits.

```python
TOOLS = {
    "search_docs": lambda q: "Refunds are allowed within 14 days.",
    "draft_reply": lambda t: "Hi! " + t,
}
COST = {"search_docs": 0.02, "draft_reply": 0.05}


def fake_agent_step(history):
    """Pretends to decide the next action from what it has already done."""
    done = [h["tool"] for h in history]
    if "search_docs" not in done:
        return {"action": "tool", "tool": "search_docs", "input": "refund policy"}
    if "draft_reply" not in done:
        return {"action": "tool", "tool": "draft_reply", "input": "You can get a refund within 14 days."}
    return {"action": "finish", "answer": "Reply drafted."}


def run_agent(max_steps=6, max_budget=0.20):
    history, spent = [], 0.0
    for step in range(1, max_steps + 1):
        decision = fake_agent_step(history)
        if decision["action"] == "finish":
            return {"status": "done", "answer": decision["answer"],
                    "steps": len(history), "spent": round(spent, 2)}
        name = decision["tool"]
        if spent + COST[name] > max_budget:
            return {"status": "stopped_budget", "steps": len(history), "spent": round(spent, 2)}
        try:
            result = TOOLS[name](decision["input"])
        except Exception as e:
            result = "ERROR: " + str(e)
        spent += COST[name]
        history.append({"tool": name, "input": decision["input"], "result": result})
        print("step", step, name, "->", result)
    return {"status": "stopped_max_steps", "steps": len(history), "spent": round(spent, 2)}


print(run_agent())
```

**Experiments (write the output status for each):**
1. Run as is. Status? Steps? Spent?
2. `run_agent(max_steps=1)`. Why does it stop? Why is a step limit essential?
3. `run_agent(max_budget=0.03)`. Which limit fires? How would your app **detect** that?
4. Change `fake_agent_step` so it **never** returns `finish` (always asks for `search_docs`). Does the loop still end? What would happen with **no** limits?
5. Add a tool that raises an error. How does the agent loop handle it, and why return the error text instead of crashing?
6. Where would you add a **human approval** step for a risky tool such as `issue_refund`?

**Real-world link:** in the Agent SDK you set limits such as maximum turns and maximum budget in the options, then check the result's stop reason to see whether a limit ended the run.

---

## Part 5 – Context management (10 min)

An agent's history has grown huge. Match each situation to the best measure: **delete stale results**, **summarize**, **external memory**, **fetch on demand**, **subagent**.

| Situation | Measure |
|---|---|
| A 40,000-token search result was used once and is no longer needed | |
| 200 turns of conversation, but only 10 decisions matter | |
| The agent must remember a user's preferences next week | |
| A huge codebase search that would flood the main context | |
| You do not know yet which of 500 documents matter | |

**Answers:** delete stale results; summarize; external memory; subagent; fetch on demand.

---

## Part 6 – Subagents and human in the loop (5 min)

1. Give two **advantages** and two **disadvantages** of subagents. (Advantages: parallel work, a clean separate context. Disadvantages: more tokens and cost, harder coordination.)
2. Which actions need a human approval gate? Money transfers, deleting data, sending messages outside. Why?
3. Why is a multi-agent system for a simple task usually overkill?

---

## Part 7 – Deployment and frameworks (5 min)

A two-person startup validated an agent prototype and has no infrastructure team. Choose:
- A) Self-host everything for maximum control
- B) A managed (provider-hosted) deployment, trading some control for speed and less overhead
- C) Never deploy without a platform team

**Answer:** B.

**Agent frameworks** (for example LangGraph or similar) give ready-made loops, state handling and orchestration patterns. Do they remove the need for evaluation? (No. You still test your own agent.)

---

## Exam-style questions (answers below)
1. Support emails are classified, then each goes to a different specialist prompt. Which pattern?
   A) Routing  B) Evaluator-optimizer  C) Autonomous agent  D) Prompt chaining
2. When prefer a workflow over an agent?
   A) Steps are known and predictable  B) Steps are open-ended  C) Never  D) Always
3. Essential for a safe agent loop?
   A) A stop condition and limits, plus guardrails  B) An unlimited loop  C) No tools  D) Temperature 0
4. Draft → critic scores → rewrite until the score passes. Pattern?
   A) Routing  B) Parallelization  C) Evaluator-optimizer  D) Prompt chaining
5. A production agent loops far too long and costs spike. Best fix?
   A) Ask the model in the prompt to stop sooner  B) Set max-turns and max-budget limits in the agent options and handle the stop reason  C) Lower `max_tokens` only  D) Use a bigger model
6. Select TWO true statements about subagents.
   A) They run in a separate context  B) They always reduce total cost  C) They can keep the main context small  D) They remove the need for limits

**Answers:** 1-A, 2-A, 3-A, 4-C, 5-B, 6-A and C.

## Check yourself
- I can explain workflow vs agent and why to start simple.
- I can name the five patterns and match scenarios.
- I can describe the agent loop, its stop condition and its limits.
- I can list five context-management measures.
- I can say when to use subagents, and when not to.
- I can explain why risky actions need human approval.

## Optional with an API key
Lab 3 in my trainer builds a routing workflow with real Claude calls. You can also take the tool loop from Lab 2 and wrap it with `for _ in range(8):` so it can never run forever.

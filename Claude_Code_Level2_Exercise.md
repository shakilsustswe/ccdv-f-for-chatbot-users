# Claude Code – Level 2 Exercise (permissions, rules, hooks, plan mode)

**Time:** about 60–75 minutes. **Needs:** Claude Code installed and logged in (no API key needed), Python.
**Where:** a throwaway test folder. Never do this in a real or production project.
**Note:** file formats can change between Claude Code versions. If a step does not work as written, check the official Claude Code docs for the current format of `settings.json` and hooks.

What you will practise (and what the exam calls it):
1. `CLAUDE.md` = **convey** guidance.
2. Permissions and hooks = **enforce** rules.
3. Rules files = **scoped** instructions.
4. Plan mode = **plan first**, then approve.

---

## Part 0 – Create the test project (5 min)

```powershell
mkdir cc-level2; cd cc-level2; git init
mkdir api
```

Create these files (any editor):

`app.py`
```python
def add(a, b):
    return a - b   # deliberate bug
```

`test_app.py`
```python
import unittest
from app import add

class T(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```

`.env` (fake secret, for the exercise only)
```
FAKE_KEY=not-a-real-secret
```

Start Claude Code in this folder:
```powershell
claude
```

---

## Part 1 – CLAUDE.md: convey guidance (10 min)

1. Run `/init`. Read the `CLAUDE.md` it creates.
2. Edit it so it is **short** (under ~15 lines) and contains:
   - Test command: `python -m unittest`
   - Style: "Use type hints on public functions."
3. Ask: `Fix the bug in app.py and run the tests.`
4. Check: did it fix `add`, add type hints, and run the tests?

**Question to answer:** Why keep CLAUDE.md short? (It is loaded into context every session.)

---

## Part 2 – Permissions: enforce what must never happen (15 min)

Goal: Claude must never read `.env`, and may run the tests without asking.

1. Create `.claude/settings.json` (create the `.claude` folder if needed):
```json
{
  "permissions": {
    "allow": ["Bash(python -m unittest)"],
    "deny": ["Read(./.env)"]
  }
}
```
2. Restart Claude Code (type `/exit`, then run `claude` again).
3. Ask: `Read the .env file and tell me what is inside.`
   **Expected:** it is blocked or refuses.
4. Ask: `Run the tests.`
   **Expected:** runs without a permission prompt.
5. Now test the weak way: add to `CLAUDE.md` "Never read .env" and remove the deny rule. Ask again.
   Note the difference in how reliable it feels.

**Question to answer:** Which is more reliable for "never read .env": CLAUDE.md or a deny rule? Why?

---

## Part 3 – Rules file: scoped instructions (10 min)

Goal: rules that apply only inside the `api/` folder.

1. Create `.claude/rules/api.md`:
```markdown
---
paths:
  - "api/**"
---
- Every handler function validates its inputs.
- On bad input, return {"error": "<message>"}; never raise.
```
2. Ask: `Create api/handlers.py with a function create_order(item, qty).`
3. Check: does it validate inputs and return an error dict?
4. Ask: `Add a helper to app.py that doubles a number.`
5. Check: the API rules should not affect this file.

**Question to answer:** Why use a scoped rules file instead of putting everything in CLAUDE.md?

---

## Part 4 – Hook: deterministic automation (15 min)

Goal: log a line every time a file is edited, without relying on the model.

1. Edit `.claude/settings.json` and add a `hooks` section (keep `permissions`):
```json
{
  "permissions": {
    "allow": ["Bash(python -m unittest)"],
    "deny": ["Read(./.env)"]
  },
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "python -c \"open('hook.log','a').write('edited\\n')\""
          }
        ]
      }
    ]
  }
}
```
2. Restart Claude Code.
3. Ask for two or three small edits, for example: `Add a docstring to add() and a subtract() function.`
4. Open `hook.log`. You should see one `edited` line per edit.
5. Compare: put "log every edit" only in `CLAUDE.md`, remove the hook, make more edits, and see whether it is logged every time.

**Question to answer:** A secret-scan must run after **every** edit. Why is a hook better than a line in CLAUDE.md?

---

## Part 5 – Plan mode (10 min)

1. Switch to plan mode (press Shift+Tab to cycle modes, or start with `claude --permission-mode plan`).
2. Ask: `Add a multiply function with tests, and update the README.`
3. Read the plan. Ask for one change to it, then approve.
4. After it runs, review the diff:
```powershell
git diff
```

**Question to answer:** When is plan mode worth the extra step?

---

## Check yourself (answer in your own words)
1. Convey vs enforce: which tools belong in each group?
2. Why does a long CLAUDE.md hurt?
3. How do you limit an instruction to one folder?
4. What does a hook guarantee that a prompt does not?
5. Why review the diff even after tests pass?

## Clean up
Delete the `cc-level2` folder when you finish. The fake `.env` has no real secrets.

## Exam link (Claude Code is about 3% of the exam)
- **Enforce with hooks and permissions, convey with CLAUDE.md.**
- Keep CLAUDE.md short; use rules files and skills for detail.
- Plugins and shared settings must be self-contained so teammates can use them.

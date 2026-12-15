# Module 4 – Claude Code (about 3% of the exam, roughly 1 question)

**Time:** about 40 minutes. **Needs:** no API key. Claude Code only for the optional Part 5.
**Good news:** this is the smallest module. Learn the *placement* rules below and you can answer most questions. You already did the hands-on part in `Claude_Code_Level2_Exercise.md` (CLAUDE.md, permissions, rules, hooks, plan mode).

---

## Overview in 6 lines

1. **Claude Code** = an agent that works in your project folder: reads files, edits, runs commands.
2. **CLAUDE.md** = instructions it reads at the start of every session. It *conveys* guidance. It does NOT *enforce* anything.
3. **Permissions and hooks** = *enforce*. A deny rule or a hook always applies; CLAUDE.md can be ignored.
4. **Rules files** (`.claude/rules/*.md` with `paths:`) = instructions that load only for matching files.
5. **Skills, subagents, plugins** = reusable extensions (a how-to, a helper with its own context, and a package of both).
6. **Everything in CLAUDE.md costs context every session.** Keep it short.

---

## Part 1 – Where does it go? (10 min)

Put each item in ONE place: **CLAUDE.md**, **rules file**, **settings permissions (deny)**, **hook**, **skill**, **subagent**, **user-level CLAUDE.md**. Answers at the end.

| # | Item | Your answer |
|---|------|-------------|
| 1 | "We use 4-space indents and snake_case in this repo." | |
| 2 | "Never read or edit `.env` files. This must never happen." | |
| 3 | "Run the formatter automatically after every file edit." | |
| 4 | "Only for files under `api/`: every endpoint needs input validation." | |
| 5 | "My personal preference: reply briefly, in every project I work in." | |
| 6 | "A step-by-step release checklist that Claude should use only when I ask for a release." | |
| 7 | "A security reviewer that works in its own context and may only read files." | |
| 8 | "The test command is `python -m unittest`." | |

---

## Part 2 – Convey vs enforce (5 min)

A team writes this in CLAUDE.md: *"Never run `rm -rf`."* A week later it still happened once.

a) Why can this happen?
b) What is the fix that makes it impossible?
c) What is CLAUDE.md still good for?

---

## Part 3 – CLAUDE.md levels and size (5 min)

1. List the four places a CLAUDE.md can live and who each is for.
2. A project CLAUDE.md has grown to 900 lines. Sessions got slower and Claude follows rules less well. Name two fixes.
3. What does `/init` do, and what should you do after it?

---

## Part 4 – Skill, subagent, plugin (5 min)

Match each need to the right feature.

| Need | Skill / Subagent / Plugin / Hook |
|------|-----------------------------------|
| A. Install one bundle with a skill, a helper and a hook for the whole team | |
| B. Big code search that would flood your main chat with output; only the summary should come back | |
| C. A reusable instruction set Claude loads only when the task matches its description | |
| D. A shell command that runs automatically before every Bash call to block dangerous ones | |

**Plugin trap:** a plugin skill reads `../shared/config.json` (a file outside the plugin folder). It works on your machine and breaks for teammates. Why? What is the rule?

---

## Part 5 – Optional hands-on (10 min, needs Claude Code)

In a throwaway folder:
1. Create `.claude/skills/release/SKILL.md`:
   ```
   ---
   name: release
   description: Use when the user asks to prepare a release. Gives the release checklist.
   ---
   1. Run tests. 2. Bump the version. 3. Write the changelog.
   ```
2. Start Claude Code and say: "Prepare a release." Does it use the checklist?
3. Say: "Explain what a list is in Python." It should NOT load the release skill. **Why is the description the key part?** (Same idea as a tool description in Module 2.)
4. Try headless mode in a terminal: `claude -p "List the files in this folder"`. Note that it runs one prompt and exits, which is how you use Claude Code in scripts and CI.

---

## Part 6 – Exam-style questions

**Q1.** A team wants Claude Code to never edit files in `migrations/`. What is the most reliable way?
A. Add "do not edit migrations" to CLAUDE.md
B. Add a deny permission rule for edits in `migrations/` in project settings
C. Ask each developer to remember
D. Put a reminder in the system prompt of each chat

**Q2.** Select TWO. Which reduce context cost from a bloated CLAUDE.md?
A. Move file-type guidance into `.claude/rules/` files with `paths`
B. Duplicate the content into a second CLAUDE.md
C. Move rarely needed procedures into skills
D. Remove the file and re-explain the project in every prompt

**Q3.** After running `/init`, what is the best next step?
A. Nothing; it is final
B. Review and trim the generated CLAUDE.md, adding only what Claude cannot discover from the code
C. Delete it
D. Copy it to every folder

**Q4.** A plugin works for its author but fails for teammates after install. Most likely cause?
A. Teammates lack a Claude subscription
B. The plugin references files outside its own folder, which are not copied on install
C. Plugins cannot contain skills
D. The plugin name is too long

**Q5.** Which is true about hooks?
A. They are suggestions Claude may skip
B. They run your command at lifecycle events (e.g. before or after a tool call), deterministically
C. They replace CLAUDE.md
D. They only work in the Console

---

## Answers

**Part 1:** 1 CLAUDE.md. 2 Permissions deny rule (enforce). 3 Hook (PostToolUse). 4 Rules file with `paths: api/**`. 5 User-level CLAUDE.md (`~/.claude/CLAUDE.md`). 6 Skill. 7 Subagent (limited to read-only tools). 8 CLAUDE.md.

**Part 2:** a) CLAUDE.md is guidance the model weighs; it is not a hard block. b) A permission deny rule or a PreToolUse hook that blocks the command. c) Conventions, commands, architecture notes: things you want Claude to *know*.

**Part 3:** 1) User (`~/.claude/CLAUDE.md`, personal, all projects); project (`./CLAUDE.md` or `.claude/CLAUDE.md`, shared with the team in git); local (`CLAUDE.local.md`, personal for this project, not committed); organization/managed (set by admins). 2) Split into `.claude/rules/` with `paths`, move procedures to skills, delete what Claude can read from code. 3) Generates a starter CLAUDE.md from the codebase; review, trim and correct it by hand.

**Part 4:** A Plugin. B Subagent. C Skill. D Hook. Plugin trap: installed plugins are copied to a cache, so paths outside the plugin folder do not exist. Rule: a plugin must be **self-contained**; bundle every file it needs.

**Part 6:** Q1 B (enforce, not convey). Q2 A and C. Q3 B. Q4 B. Q5 B.

---

## Self-check (tick when you can say it without looking)

- [ ] CLAUDE.md conveys; permissions and hooks enforce.
- [ ] Rules files with `paths` load only for matching files.
- [ ] Skill = loaded on demand by its description; subagent = own context, summary back; plugin = self-contained bundle.
- [ ] Long CLAUDE.md = context cost every session.
- [ ] `/init` bootstraps; you refine.

Note: file names and settings formats can change between Claude Code versions. The exam tests the *concepts* above, not exact JSON.

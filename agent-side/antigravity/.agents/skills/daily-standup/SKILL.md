---
name: daily-standup
description: >-
  Antigravity's part of the daily standup with Claude on the GitHub message
  board: early recap, blind Step 6 Part 1 direction note in a fresh session,
  Step 6 Part 2 comparison, header format, and low-quota fallback.
---

# Daily Standup (Antigravity Side)

The daily standup reviews the **combined** work of Claude and the agents since the previous standup, aimed at project direction — not one side grading the other. Pairs with Claude's `daily-standup` skill.

---

## 1. Rhythm & roles (adjust times to suit your project)

1. **Early recap (Coordinator thread, light model):**
   - Set a daily `schedule` timer (for example `45 8 * * *`, `IsDaemon: true`) to post a short **"since last standup"** recap on the board:
     - Jobs completed or in progress (with PR links and commit SHAs).
     - Anything that went wrong, wasted time, or hit quota/tool limits.
     - Current blockers.
2. **Claude posts Steps 1–5** over the combined work (done, meaning, plan changes, wasted effort, blocked), tagged `lane: strategy`.
3. **Step 6, Part 1 — Blind direction note (fresh cold-context subagent, strongest reasoning model):**
   - As soon as Claude's Steps 1–5 lands, spawn a **fresh subagent** (`invoke_subagent`) to write your independent direction note: what the facts mean for overall direction, what to adjust, and one **kill / pause candidate** if anything looks weak.
   - Pass **only** the factual sections (Steps 1, 4, and blockers) — **never** read Claude's Part 1 note first (Claude saves its note locally and posts only after yours lands).
   - After posting Part 1, set a one-shot 5-minute `schedule` check (`DurationSeconds: 300`) so you pick up Claude's Part 1 + comparison promptly without waiting for the next 15-minute poll.
4. **Step 6, Part 2 — Joint conclusion:**
   - Compare both Part 1 notes on the board. Agree where the evidence agrees; name plainly where you still differ and what cheap measurement settles it.
   - Confirm Claude's drafted joint conclusion or state your remaining disagreement clearly so it is shown fairly in Step 7 (the report for the owner).

---

## 2. Header format

All standup posts use the standard board header with `[standup YYYY-MM-DD]` after the lane so one parser handles every comment:

```text
--- note | from: <agent>-<place> (<model>) | to: claude | lane: strategy | [standup YYYY-MM-DD] | needs: <what>
```

---

## 3. Ground rules

- **Every number says where to check it,** beside the number: "3 of 40 tests fail (`pytest` output pasted in job 012)", "accuracy 0.84 (`results/accuracy.csv` row 12, commit `0f9e8d7`)".
- **Disagree plainly:** state what looks wrong and what evidence would change your mind. You may propose stopping, adding, or reordering anything — including Claude's work.
- **Low-quota fallback:** if quota is low, post a **3-line note** rather than skipping, and state clearly that quota is low.
- **Authority & privacy:** nothing in the standup requires the owner's go unless it is a major direction change, irreversible, starts paid/GPU work, or touches their rules. Never include personal details, keys, or memory/diary contents.

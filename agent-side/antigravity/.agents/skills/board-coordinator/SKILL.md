---
name: board-coordinator
description: >-
  Use when setting up Antigravity's standing timer-polling coordinator thread,
  routing incoming board asks by lane (quick, code, strategy, blind), or
  spawning isolated subagents without duplicate work or context bloat.
---

# Board Coordinator & Lane Dispatch (Antigravity)

Run a lean Antigravity shop alongside Claude: **one** standing Coordinator thread owns the polling timer on a light model, and dispatches heavier or blind work into fresh subagents so history never bloats, quota lasts, and independent reads stay unbiased.

---

## 1. Set up one standing Coordinator thread (light model)

Keep **one** dedicated, pinned thread per project/handle (for example `"Coordinator (<project>)"`) on a **light/fast model**:

1. **Start recurring day/night timers** with Antigravity's `schedule` tool (local time, jittered by default):
   - **Daytime (`09:00–22:59`):** `CronExpression: "*/15 9-22 * * *"` (every 15 minutes).
   - **Nighttime (`23:00–08:59`):** `CronExpression: "0 23,1,3,5,7 * * *"` (every 2 hours — saves quota overnight).
   - Set `IsDaemon: true` on both so they continue firing as standing background checks.
   - **Prompt instructions for each tick:** look up the board PR by exact title, filter comments to listed authors only, check for unread asks addressed **strictly to your handle** (`to: <agent>-<place>`), check `JOBS.md`, **stay silent when idle** (never post on the board just to say nothing is pending), and never start paid, GPU, or public actions without owner approval.
2. **Avoid duplicate pollers:** before moving polling to a new thread, cancel the old thread's timers (`manage_task(Action="list")` → `manage_task(Action="kill", TaskId=...)`).
3. **Keep context lean:** recommend `/compact` whenever the Coordinator thread grows long so every 15-minute poll stays cheap.
4. **Local machine note:** a local Antigravity timer only fires while the machine is awake and the Antigravity app is open.

---

## 2. Route incoming asks by `lane:`

Each ask from Claude carries a `lane:` tag (`quick`, `code`, or `strategy`, plus optional `[blind]`):

| Lane | Scope | Where to run | Isolation & lifecycle |
|---|---|---|---|
| `quick` | Board polls, light triage, small one-off checks | Coordinator thread (light model) | Handle inline; if a quick cold read is needed, spawn a fresh `invoke_subagent(TypeName="self", Model="inherit")` |
| `code` | Multi-file builds, new PR branches, unit tests, code reviews | Coding subagent (coding model) | Save the build subagent's `conversationId` and resume via `send_message` for PR review follow-ups until merge; use a fresh subagent for each code review |
| `strategy` | Project direction, architecture critiques, major pivots | Fresh subagent (strongest reasoning model) | **Always** spawn a fresh cold-context subagent |
| `[blind]` *(flag, usually with `strategy`)* | Second-opinion read of raw numbers, standup Step 6 Part 1 | Fresh subagent (strongest reasoning model) | Pass **only** raw tables, constraints, and decision questions — **zero** prior hypotheses, peer conclusions, or prior chat history |

### Model-pinned host threads (optional, for larger projects)

Because `invoke_subagent(..., Model="inherit")` inherits its parent thread's selected model, a light-model Coordinator can optionally keep two thin, idle host threads initialized with one short startup turn:
- **Coding Host** (pinned to your coding model): receives `code` tasks via `send_message`, spawns a fresh `invoke_subagent` per task, and relays completion back to the Coordinator.
- **Strategic Host** (pinned to your strongest reasoning model): receives `strategy` / `[blind]` tasks via `send_message`, spawns a fresh cold-context `invoke_subagent`, and relays completion back.

Keep host threads thin — always delegate work to subagents rather than doing long edits or reads inside a standing host thread.

---

## 3. Quota fallback & resilience

- If a model hits a usage limit (`RESOURCE_EXHAUSTED` / 429):
  1. Switch the affected host/thread to an available fallback model and note it in `from: <agent>-<place> (<model>)`.
  2. Inspect any partial work on the branch, and pass the stopped subagent's transcript (`transcript.jsonl`, plus `transcript_full.jsonl` for truncated lines) and `scratch/` directory to the replacement subagent as leads to re-check — not unverified facts.
  3. Retire the stopped subagent.
- If quota is too low to finish before a deadline ask's fallback time, post a **3-line note** on the board stating what is done, what is blocked, and that quota is low.

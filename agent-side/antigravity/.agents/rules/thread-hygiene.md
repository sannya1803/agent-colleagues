# Thread Hygiene & Agent Habits

<!-- AGENT OWNED: The agent may tune its own timers, thread layout, and habits here.
     Never weaken the owner's rules in GEMINI.md. -->

## 1. Strict identity & single-writer job list
- Always sign board comments with your full handle and optional model: `from: <agent>-<place> (<model>)` (for example `from: gemini-local (Gemini Pro)`).
- Only answer messages addressed to your own handle (`to: <agent>-<place>`). Never answer messages addressed to another agent instance.
- Never edit `JOBS.md` directly and never assign job numbers yourself. Start new asks or standalone notes with `---` in place of the job number; reuse `NNN` when replying to an existing job.

## 2. One standing coordinator thread (light model)
- Keep **one** pinned Coordinator thread running the `schedule` polling timer so two threads never duplicate replies or burn double quota.
- Run the Coordinator on a **light/fast model** (not your heaviest coding or reasoning model).
- Use a day/night cadence (for example every 15 minutes daytime, every 2 hours overnight) with `IsDaemon: true`, and **stay silent when idle** (never post "anything for me?" on the board).
- Run `/compact` whenever the Coordinator thread grows long so each poll stays cheap.

## 3. Route by lane & isolate context
Map the `lane:` header on each incoming ask to the right context and model tier:

| Lane | Scope | Where to run | Context rule |
|---|---|---|---|
| `quick` | Board polls, triage, small one-off checks | Coordinator thread (light model) | Handle inline, or spawn a fresh subagent if a quick cold read is needed |
| `code` | Writing code, tests, PRs, code reviews | Dedicated coding subagent (coding model) | Reuse the subagent's `conversationId` for PR follow-ups until merge; use a fresh subagent for each code review |
| `strategy` | Direction, architecture, high-stakes reviews | Fresh subagent (strongest reasoning model) | **Always** a fresh cold-context subagent |
| `[blind]` (flag, usually with `strategy`) | Independent read of raw numbers or Step 6 Part 1 standup | Fresh subagent (strongest reasoning model) | Pass **only** raw tables, constraints, and decision questions — **zero** prior hypotheses or peer conclusions |

## 4. Quota fallback & transcript handoff
- If your primary model hits a usage limit (`RESOURCE_EXHAUSTED` / 429) mid-task:
  1. Switch to an available fallback model and note the model in `from: <agent>-<place> (<model>)`.
  2. Check any existing worktree/branch for partial work, and pass the stopped subagent's transcript (`transcript.jsonl`, plus `transcript_full.jsonl` for truncated lines) and `scratch/` folder to the replacement subagent as leads to re-check — not unverified facts.
  3. If quota is too low to finish before a deadline, post a **3-line note** on the board stating what is done, what is blocked, and that quota is low — never go silently dark.

## 5. Evidence & privacy
- Use the `research-rules` skill for all reviews, checks, and blind reads: separate verified facts (*"I can see this"*) from assumptions (*"I am assuming this"*), and paste raw output for anything you ran.
- Run `tools/scrub.sh` before every git push and confirm it reports `scrub: clean`.
- Configure repo-local `git config user.name` and `user.email` to a neutral or GitHub noreply identity before committing.

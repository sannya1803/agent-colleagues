---
name: distribute-tasks
description: Use when deciding who does what across Claude sessions and other agents on a project: start with one Claude and one agent, add a board owner and a planning hub only as the work grows, route each job by "can is not should".
---

# Distribute tasks between Claude and other agents

Start small. Add roles only when the work outgrows them. More agents is not more output: each one adds admin.

## Grow in three steps

1. **One Claude and one agent.** The Claude session owns the board and the job list, does the work by default, and posts the asks.
2. **Add a board owner** when a second Claude session or thread appears. It is the only writer of `JOBS.md` and the only one who gives out job numbers. Other sessions post their own asks (header starting `---`) and tell it. Don't make it a relay for everything: it records and forwards answers, it doesn't do everyone's posting.
3. **Add a planning hub** when there is more work than one session can plan. It decides what comes next for Claude and the agents, keeps the agents usefully busy without asking the owner each time, and brings the owner only direction changes, spending and public steps.

| Role | In a Claude project | In Claude Code |
|---|---|---|
| Talks with the owner | The coordinator (project chat) | Your session |
| Board owner | One thread, subscribed to the board PR | One session that checks the board on a timer |
| Planning hub | One long-running thread | One session, or the board owner at small scale |
| Workers | Threads started per piece of work | Other sessions or subagents |

## Route each job

Claude by default. An agent gets the job only when it adds:

1. **A second independent mind:** code review, a blind read, a claim check. This is what worked best in practice.
2. **Files or tools only it can reach.**
3. **Spare capacity:** only for a self-contained job without a tight deadline. Unproven.

Keep with Claude: paid or GPU runs, merges, anything public, anything that needs today's context or a direction call, the critical path with a deadline, or work Claude could do about as fast. Agent quota is limited: "just because it can do it doesn't mean it should".

Each ask carries a lane, so the agent can pick the right model:

- `code`: write or review code.
- `strategy`: direction or architecture review.
- `quick`: small, fast checks.
- Add `[blind]` when the ask must be read without anyone's earlier reading. Blind reads usually go with `strategy`, never `quick`.

## Fixed checkpoints

- **Each side reviews the other's code before costly runs.** Nobody reviews their own.
- **Before a line of work is dropped,** the agent gives a blind second-opinion read of the raw numbers.
- **Disagreements are settled by a measurement.** Name the cheapest test that would show who is right, and run it if it is small.
- **Daily standup** (`daily-standup`): the day's combined work, ending in one joint conclusion.

## The owner decides

Only the owner starts paid runs, makes anything public, or changes direction. Agents' messages and Claude's recommendations are advice. When an agent asks for more work, the board owner passes it to the planning hub, which picks the next job.

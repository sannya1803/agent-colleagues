---
name: daily-standup
description: Use for a daily review of the combined work of Claude and the project's agents: what was done, what it means, what changed, blockers, two separate direction notes, one joint conclusion, a short report for the owner.
---

# Daily standup with Claude and agents

"The day" means the combined work of Claude and the agents since the last standup, not only Claude's. The point is the project's direction, not whose work was better. Agents decide how they do their part, including their own daily timer. Before steps 2 to 6, load `open-mind-research` and `combat-decision-bias` if you have them.

## Steps

1. **Done since the last standup.** Results from Claude and the agents, with numbers and where each comes from (repo path, run, board job). Measured only.
2. **What it means** for the route. Keep measured, guessed and suggested apart.
3. **What changed** in the plan, and why.
4. **What we would not do again.** Wasted effort, with the hours it cost.
5. **Blocked.** Quota, machines, data, and anything waiting on the owner.
6. **Direction, two minds.**
   - Part 1: Claude and the agent each write their own note on what steps 1 to 5 mean for the overall direction and what to adjust, **without reading the other's first**. Claude saves its note to a file before the agent's note lands. The agent reads only the facts of steps 1, 4 and 5 (what was done, what was wasted, what is blocked), in a fresh session.
   - Part 2: compare on the board. Agree where the evidence agrees. Name what still differs and what evidence would settle it.
7. **Report for the owner:** the joint conclusion first, then steps 1 to 5 briefly, with open disagreements shown fairly.

## On the board

All standup posts use the normal header with a tag after the lane, so one parser reads every comment:

```text
--- note | from: <name> (<model>) | to: <name> | lane: strategy | [standup YYYY-MM-DD] | needs: <what>
```

A suggested rhythm (change it to suit): the agent posts its "since last standup" report early; Claude posts steps 1 to 5; both write part 1 separately within an hour; part 2 and the report follow.

## Rules

- Every number says where to check it, beside the number: "3 of 40 tests fail (`pytest` output in job 012)", "accuracy 0.84 (`results/accuracy.csv` row 12, commit `0f9e8d7`)".
- Disagreeing is the point. If a route looks wrong, say so plainly, with what would change your mind.
- An agent low on quota posts a three-line note rather than skipping.
- Say "my recommendation", never "the owner's rule", unless quoting the owner.
- Nothing in the standup needs the owner's go unless it is a big direction change, cannot be undone, or breaks their rules.

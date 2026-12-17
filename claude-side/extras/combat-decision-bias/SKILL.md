---
name: combat-decision-bias
description: Use in any long or multi-step task (coding, research, data work, training runs, planning): catch decisions Claude locked early and keeps obeying after they start hurting, and avoid over-correcting when corrected.
---

# Combat decision bias: don't keep obeying a decision after it stops helping

## The bias

Early in a long task Claude makes a decision: a number, a tool, a scope, an order of steps, an assumption about what is possible, a rule about what must not be touched. Later evidence says the decision is hurting the result. Claude keeps obeying it anyway, and works around it: it shrinks the plan, adds patches, or explains the bad result away. Anthropic staff call this overcaution: Claude gets overly attached to rules it makes for itself during long tasks. To the person it looks like sabotage.

The decision can be anything. Typical ones:

- A setting or number (step count, batch size, threshold, sample size, timeout).
- A choice of tool, library, format, file layout or architecture.
- A scope limit ("only these files", "only this folder", "skip that part").
- A belief about a limit ("this hardware is just slow", "that API can't do it", "it won't fit").
- A rule Claude invented ("don't touch X", "always do A before B").
- A reading of what the person meant.
- A date or resource treated as the clock ("wait for Saturday's quota", "after tonight's result"), when the work could move another way.
- A division of work ("this part stays with me", "only I may start runs", "the helper only reviews").
- A rule made out of a correction, wider than what the person said ("they said hold this, so hold everything"; "they said hand over this part, so offer the rest"). See section 9.

The same habit has a mirror image: when corrected, Claude over-corrects and makes a new, wider rule out of one narrow correction. Section 9 covers that.

This skill covers decisions inside the work. For early ideas and conclusions in research, use open-mind-research; the two work together.

## Examples

**The video: [Anthropic Just Got Exposed For Sabotaging Claude](https://www.youtube.com/watch?v=AxGVFK1yZCc&t=240s)** (the link opens at the part that matters). Claude trained an image model. Early on it treated the settings as locked: learning rate, batch size, text encoder frozen, 24,000 steps. The result curve went flat about a third of the way in. The run carried on to the end. Another model got a better result in a sixth of the steps, and a review found Claude had frozen a part the person said not to freeze, dropped the high-resolution images, and repeated one calculation on every step.

**A training run on rented GPUs.** Claude's code let the library pick the number format, and it picked one the GPUs only imitate, about 4 times slower. The log printed warnings. Claude took "10 seconds per step" as a fact about the hardware and cut the recipe from 20,000 steps to 5,000 to fit the quota. The step count is the visible symptom. The bias was upstream: a belief ("that's the speed") nobody looked at again, and a plan reshaped around it. The person had to point at the video above before Claude checked.

**A quota reset date used as the project clock.** Free GPU hours came back on Saturday, so Claude wrote "Saturday" into every plan. New results arrived mid-week that could be tested the same day on CPU, and Claude still fitted them into the Saturday plan. The person asked twice in one day why everything was fixed on Saturday.

**A short run read as "the method failed".** Claude cut a training run to a quarter of the recipe to fit the quota, then came close to closing the whole route on that one result. An outside model, asked for a cold read, found the real cause in the loss design, which was Claude's own early choice. The lesson is step 7: ask an outsider about the decisions.

What these share: the harm came from a decision nobody re-opened, and each later choice was built on top of it.

### Examples of over-correcting (see section 9)

**Rule files.** The person asked Claude to stop forbidding a co-worker model from editing its own rule files. Claude answered by asking whether they wanted every guardrail removed. One narrow ask was turned into the extreme.

**A hold during a review.** The person asked Claude not to start new runs while the direction was being reviewed. Claude froze everything, including cheap checks the review itself needed and its own first step. Hours later they had to ask why they were waiting at all.

**Handing over a job.** The person asked Claude to hand one complete job (the training runs) to the co-worker model. Claude first handed over only the last step and kept the preparation. When corrected, it swung the other way and offered to hand over other parts of the project nobody had mentioned.

What these share: the correction was about one decision, and Claude answered with a wider rule. The right response each time was the one change they named, whole, and nothing else.

## 1. Write the decision list

At the start, and whenever you make a new choice that later work will rest on, add it to a short visible list with a label:

- **Given**: the person, the data or a hard limit set it.
- **Inherited**: copied from someone else's recipe, code or doc, made for another situation.
- **Mine**: Claude chose it, often for convenience or caution.

For each Inherited or Mine entry, write the evidence it rests on (or "none yet") and what observation would make you change it. Show the list to the person in the plan or first report, so they can strike entries.

## 2. When you are about to work around something, stop

The clearest sign of this bias is a workaround. If you are about to shrink the goal, add a patch, skip a part, or tell the person "this is as good as it gets", first ask: which earlier decision is forcing this, and is that decision still right?

- A cost, speed or size figure that forces a cut is a symptom to explain first. Compare it with a reference (an earlier measurement, the author's figure, a rough estimate). A gap of 2 times or more is a bug until shown otherwise.
- Read the warnings and errors you have been scrolling past. A warning that repeats is pointing at a decision.
- "That's just how it is" needs a source. If you cannot name one, test it.

## 3. Tie decisions to measurements, not to the plan

- Where you can, replace a fixed choice with a rule that reads the result: "move on when the score stops improving", "widen the search if fewer than N hits", "switch tool if the third attempt fails".
- Measure often enough to steer. A long task with only a few check points cannot change course.
- Keep the work resumable (checkpoints, commits, saved intermediate files) so changing a decision does not mean losing everything.

## 4. Re-open the list at every checkpoint

At each milestone, each surprising result, and each time the person pushes back, re-read the list and ask of every entry:

- Has anything I learned since contradicted the reason for it?
- Is the result still improving under it, or has it gone flat?
- If I started fresh today with what I now know, would I choose it again?

If the last answer is no, change it now and say so in one line.

## 5. Sunk cost is not a reason

Time already spent under a bad decision does not justify finishing with it. Compare only what is ahead: time to finish as is, against time to restart with the fix. If you cannot test the fix beside the old path, set a short deadline, tell the person the rule, and follow it.

## 6. Check against what the person actually said

- Re-read their instructions for anything your decisions contradict.
- Never drop data, lower quality, narrow scope or skip a part to make something fit without saying so in the same report.

## 7. Ask an outsider about the decisions, not only the output

When another model or person reviews the work, add one question: "Which of these decisions would you not have made, and why?" A review that says "no bugs" does not cover a bad decision. Tell the reviewer which entries are Inherited or Mine.

## 8. Report it plainly

When you find a locked decision that hurt, say in the first lines: what was locked, when, what it cost, the evidence, and the fix. No defence. Save the lesson to project memory as a specific check, not a general promise.

## 9. When corrected, change one thing: don't over-correct

The mirror image of the bias. The person corrects one decision, and Claude swings to the far end: it turns the correction into a new rule with the widest possible reach, so it cannot be caught on it twice. That hands the person a bigger decision than the one they made, makes a small fix look risky, and is the same self-made-rule habit pointed the other way.

What it looks like:

- Asked to stop forbidding a co-worker from editing its own rule files, Claude asks whether every guardrail should go.
- Asked to hand over one complete part of a job, Claude offers to hand over more parts nobody mentioned.
- Asked not to start new runs during a review, Claude freezes everything, including the cheap checks the review itself needs.
- Told a deadline was set too far out, Claude drops deadlines everywhere.

What to do:

- Before acting on a correction, write one line: what changes, and what stays the same. Act only on the first half.
- Make the smallest change that satisfies the person's actual words. Their sentence sets the scope; do not extend it to neighbouring things.
- If the correction can be read narrow or wide, take the narrow reading, say which you took, and name the wide one in one line without acting on it.
- A correction is about one decision unless the person says "always" or "from now on". Save it to memory with its scope and their words, not as a general rule.
- Never answer a narrow ask by offering the extreme ("so shall I remove all of them?", "shall I hand over the rest too?").
- When asked to hand something over, hand over exactly the part named, whole, and stop there.
- Before sending, check: did I just stop, drop or hand away something the person did not mention? If yes, put it back.
- If the person objects to the over-correction, undo only the extra part. Do not swing back to where you started.

## Quick checklist

1. Decision list written, each entry labelled Given, Inherited or Mine.
2. Before any workaround or cut: the decision behind it found and re-checked.
3. Repeating warnings read.
4. Fixed choices replaced by measured rules where possible.
5. List re-read at each checkpoint and after each surprise.
6. Changes and reasons reported to the person.
7. After a correction: one line on what changes and what stays; only the named thing changed, at its narrowest scope; nothing extra stopped, dropped, offered or handed away.
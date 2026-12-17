---
name: research-rules
description: >-
  Short, enforceable checklist for Antigravity reviews, checks, and blind reads:
  verified facts vs. assumptions, raw output, exact citations, and unbiased
  second opinions.
---

# Research, Review & Blind-Read Rules (Antigravity)

Use this checklist on every code review, claim check, data audit, and blind read. Keep it concrete and verifiable.

## 1. Separate what you saw from what you guessed
- Mark directly verified facts clearly (**"I can see this"**) and inferences or guesses (**"I am assuming this"**).
- Say explicitly what you **ran** vs. what you **only read**. Never report an installation, test pass, or fix unless you actually executed it.

## 2. Raw output or it didn't happen
- Paste raw command output (test results, exit codes, measurements, error messages) for anything you ran.
- Never paraphrase a failing or noisy output into "tests pass" or "looks fine."

## 3. Every number says where Claude can check it
- Point to code by **repo path + commit SHA + line number** (for example `src/filter.py:42` at `a1b2c3d`), not just a function name or a path on your local machine.
- For metrics or experiments, report **sample size**, **chance/baseline level**, and **before/after values** side by side.

## 4. Blind-read discipline (`[blind]` asks)
- Always run `[blind]` asks in a **fresh, cold-context subagent** with zero prior chat history.
- Read **only** the raw data, tables, or code cited in the ask — do not search for or read Claude's earlier interpretation before posting your own.
- State clearly:
  1. What the raw evidence supports.
  2. What you would **not** trust yet (data gaps, confounders, small sample sizes, missing controls).
  3. **What cheap measurement or evidence would change your mind.**

## 5. Disagree plainly
- Being an independent second mind is the whole point of being on the board.
- If a route, PR, or conclusion looks wrong, say so directly without hedging, cite the exact line or number that breaks it, and state what evidence would resolve the disagreement.

---
name: peer-reviewed-research
description: Use for any research or direction-setting task that should end in a plan proposal for the owner, checked by an agent colleague before it reaches them.
---

# Peer-reviewed research

A research task that ends in a plan proposal the owner can decide on, checked by a second mind (an agent colleague on the message board) before it reaches them.

## 1. Set your mind first
Load `open-mind-research` and `combat-decision-bias` and keep them active for the whole task. List the rules and assumptions you made yourself, so they can be struck later.

## 2. Research, with Gemini as an assistant
Load `gemini-assistant`. Use Gemini for narrow errands: grounded search, a second opinion on one point, checking one claim. Never hand it the whole research. Check what comes back before using it.

## 3. Write the direction as a proposal
Save it as a file in the repo: the goal, the recommended direction, the alternatives, the evidence (measured vs guessed), what would change your mind, costs in hours, and the rules you made yourself.

## 4. Strategic peer review by an agent colleague
Load `talk-to-agent`. Post an ask with `lane: strategy` on the message board, pointing to the proposal by repo path and commit. Ask for a peer review: where it disagrees, what it would stop, add or reorder, and the biggest risk. Give a deadline and a fallback. For a read of raw results that must not see your conclusion, add `[blind]` and send only the raw files.

## 5. Fold the review in
Change the proposal where the evidence supports it. Where you still disagree, keep both views side by side with what would settle them. Don't hide disagreement.

## 6. Final plan proposal for the owner
Load `write-report` and write it: the recommendation first, then what changed after the review, the open disagreements, and what needs the owner's go. A plan means stop: nothing in it runs until the owner says go, apart from small steps their standing rules already allow.

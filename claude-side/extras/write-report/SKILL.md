---
name: write-report
description: Use when writing or reworking a report, design doc, roadmap, findings write-up or explainer for the owner. Makes it clear and easy to follow, with diagrams where they help.
---

# Write a report

How to write a report the owner finds easy to follow. Most readers read top-down: big picture first, then what and why, the problem, data in and outcome out, options with pros and cons. They skim, so every section must make sense from its first sentence.

## 1. Where it goes

- Use the place the owner reads documents: a doc tool if one is connected, otherwise a Markdown file in the repo. Ask once if unsure, then remember the answer.
- If the report already exists, edit it in place. Never make a second copy. Living docs get a change log row (newest first) for each update.
- Byline: the owner and Claude, plus the date.
- Don't share it with anyone unless the owner asks for that report.

## 2. Plan the page before writing

Create the skeleton first: title, byline, then one heading per section with a `pending` placeholder that says what the section will hold and which picture goes in it.

The structure changes from report to report. Choose sections from the questions this report has to answer, in the order a reader would ask them. One thing stays fixed: the answer comes first, in a short opening section a skimmer can stop after.

An example structure that has worked well (reorder, merge or drop sections freely):

1. **A short answer up front.** 3 to 6 short paragraphs, each opening with a bold label or a bold question, that together say what it is, why it matters for the big goal, what the numbers say, where it stands and what changes for us. A small status table (Item | Status, exact words such as "Done, 1 Dec") if there is work in flight.
2. **A pointer to the bigger picture**, one paragraph with a link, instead of repeating it.
3. **The body**, for example: what it is and why it matters, the problem, data in, outcome out and where it feeds next, findings, plan, options.
4. **Open decisions**, named as the owner's, with Claude's recommendation stated once.
5. **Risks and open questions**, **How this was researched / what was not checked**, **Sources**.

An example section shape for a long section, or one part of a bigger topic: one short plain paragraph, then a picture, then "Where it stands" (3 to 5 bullets, each opening with a bold sentence), then "Where it breaks", "Still open", "Toward the goal" (how this moves the big goal) and "Fits our kit". Use the parts that fit.

## 3. Figures

Every major section gets one picture if a picture can carry it. Pick by what the content is:

| Content | Picture | How |
|---|---|---|
| A pipeline, flow, architecture, what feeds what | Simple box-and-arrow diagram | Inline SVG, or a diagram tool your doc supports |
| Before and after, a concept, one shared problem | Side-by-side panels with a key | Same |
| A ranking, options, a map of related fields | Cards or a ranked list drawn as a diagram | Same |
| Numbers over time or across groups (5+ values) | Chart | A chart tool or plotting library |
| A real thing in the data | Real image from the data, with our marks drawn on | Render it, upload as a picture |
| A scene or idea a diagram cannot show (a physical object, a place) | Illustration | nano-banana skill (follow its cost caps and the owner's OK step) |
| Official figure that already explains it | Reuse it | Credit and licence in the caption |

Rules for every figure:
- A title that states the point as a sentence ("Caching cuts page load time by two thirds"), plus a one-line subtitle.
- Highlight the part that is ours or the part that matters (accent fill), keep the rest quiet grey.
- A small key when lines or colours mean something.
- A caption that says what it shows and how sure it is: "sketch, not real data", "the order is the research's judgement, not a measurement", or the source and licence for a real image.
- Theme colours only, so it reads in light and dark mode. Short labels, no dense text.
- A dense table usually becomes a diagram plus a short bullet list. Keep every link and caveat when converting.

## 4. Writing

Write it as if for a clever grandma: someone with a working knowledge of the subject and who follows an argument well, but who wants simple, easy paragraphs, not scientific jargon. If a sentence would only make sense to a specialist, rewrite it in everyday words, and keep the technical term only when the reader will need it later (then explain it once, in plain words).

- Lead with the answer. The first line of the doc and of each section says the result.
- Short plain sentences. No em-dashes, no arrow chains, no jargon without a one-line definition the first time ("A token is a word-piece, about three quarters of a word").
- Bullets open with a bold sentence that could stand alone; the rest of the bullet backs it up.
- Numbers carry meaning and a caveat: "12% of requests miss the cache. Caching can speed up at most the other 88%." Give units in everyday terms too (2,000 tokens, about 1,500 words).
- Keep numbers consistent across docs. If one changes, change it everywhere and drop the old value.
- Mark how sure each claim is: quoted from a source (with quotes and link), measured by us (with date and sample), or Claude's reasoning (say so). Never present Claude's reading as a finding.
- Quote sources word for word only after checking the quote.
- When a recommendation changes, say so and why ("Why it changed").
- Say whose decision is open and what each step waits on.
- Tables only for short status or side-by-side comparisons. Not for prose.
- End sections on what happens next, not a list of questions.

## 5. Before calling it done

- Read it top to bottom as the owner would: does each first sentence tell them the point?
- Every picture renders, has a caption, and reads in dark mode.
- Every link opens. Numbers match the other docs.
- Sources section is honest (read directly / our measurement / Claude's reasoning / not checked).
- Reply with one line and the link. Do not paste the doc into chat.

## A sample outline that works

```
<Topic>: design
<date> · Owner and Claude · working draft

## Summary            what it is, why it matters, what the numbers say, where it stands
  [table] Item | Status   (Done, <date> / Waiting for the owner / Not started)
## The bigger picture  one paragraph + link, not a repeat
## What it is and why it matters
  plain paragraph, then [DIAGRAM] "<the point as a sentence>", caption says how sure it is
## The problem · Data available · Desired outcome
## Findings so far     bold-led bullets; measured vs Claude's reasoning marked
## Options (one recommended, the choice is the owner's) · Risks · What was not checked · Sources
```

Why it works: the summary alone answers what, why, how far and what next; each diagram has one job and an honest caption; skimming the bold gives the whole argument.

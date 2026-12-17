---
name: gemini-assistant
description: Use before asking Gemini anything through an API key - grounded web search, a second opinion on code or a plan, checking one claim. Gemini runs narrow errands; Claude stays the researcher. For pictures see nano-banana.
---

# Gemini as an assistant (a research assistant, not the professor)

Claude stays the researcher. It plans the research, reads the real sources, decides what is true and writes the text. Gemini runs errands: "find me X", "where does Y say Z", "list the known W". Every errand comes back as a **lead**, and Claude checks it before anything rests on it.

**Why it's worth using:** Gemini with Google Search grounding searches the web through Google's index: any site, any language, including pages your own fetch tools can't reach, and non-text media (videos, PDFs). Reach for it when your own searching comes up thin, or when you want a second opinion from a different model.

This is Layer 1 of agent-colleagues: one-off calls with your own key. For a co-worker with its own workspace, use the message board (`talk-to-agent`).

## 1. Setup

- Your own key in the environment: `GEMINI_API_KEY` (from Google AI Studio). For a Vertex AI key, also set `GEMINI_BACKEND=vertex`. Never print, log or commit the key.
- Helper: `ask_gemini.py` beside this file. It keeps a conversation, asks with grounding, and counts calls against a daily cap (`GEMINI_MAX_CALLS`, default 100).
  ```bash
  python3 ask_gemini.py --chat chat.json "first public release of the Rust programming language"
  python3 ask_gemini.py --chat chat.json "who announced it, and is the announcement still online?"
  ```
- Model: `GEMINI_MODEL`, default `gemini-3.5-flash`. Flash is enough for research.
- Costs: a few cents or less per question at the time of writing, plus grounding fees past Google's free allowance. Check Google's price page and set your own caps.

## 2. Good errands
- **Find where something is written.** Give it a claim, get back a source to open.
- **Reach what you can't.** Grounded search reads Google's copy of a page. Never point it at a site to scrape it for you.
- **Non-text media.** A talk or lecture on a topic, with the link and the minute mark, so you can watch or read the transcript yourself.
- **Lists and gaps.** "List the known X." Good for finding what you missed, never proof of a complete list.
- **A second pair of eyes.** After you draft, ask "what does recent work say against this claim?"
- **When you're stuck.** One well-aimed question is cheap compared to many failed searches.

## 3. When not to
- **Never the whole task.** Not "research X and write a summary". Its summaries mix guesses from blogs and videos in with facts, and read as confidently as the true parts.
- **Not as a source.** "Gemini says" is never a citation. A fact needs a real source a reader can open.
- **Not where recall matters.** It finds what it finds. Never read "Gemini found nothing" as "there is nothing".
- **Not when you can read the source yourself** cheaply.
- **Not for taste or decisions.** Those are the owner's and Claude's.
- **Nothing private goes out.** No personal details, keys, or private data beyond what the errand needs.

## 4. How to ask: like a search box, with follow-ups
- **Start short**, then narrow in follow-ups in the same chat. Long prompts that dump every detail up front do no better.
- **One topic per chat.** Start a new chat for a new topic.
- **Ask for evidence:** page URL, page title, the exact quoted sentence, the kind of source; "not found" rather than a guess. The helper's system line already asks for this.
- **If an answer drifts,** say what's wrong once; if it repeats, start a new chat with a better first question.
- **For batch jobs,** one fixed prompt per item; ask for prose first, then JSON on its own line, because pure-JSON answers lose the grounding citations.

## 5. Check its work, every time
1. **Open every link.** It can invent or mangle URLs even when the fact is right. Trust the grounded sources list and the quote, not a URL in the text.
2. **Find the quote on the real page.** If the page doesn't say it, drop the claim.
3. **Read the context.** "Estimated" is not "measured"; a forecast is not a result; a draft is not the final version.
4. **Weigh the source.** Papers, official records and named experts count. A video or blog counts only if it points to one of those, and then cite that one.
5. **Spot-check with known answers** when running many questions: slip in 1 to 3 whose answer you already know. Any wrong answer stops the batch.
6. **Answers vary run to run.** Never overwrite a checked result with a later empty one.
7. **Anything you couldn't check** is left out, or labelled "Gemini says (unchecked)" in private notes only.

Tell the owner what Gemini found and what you checked, in one line: "Gemini pointed to X; I read it: it confirms A, not B."

## 6. Keep the raw answers
Save each chat (`--chat file.json` does it) beside your work, so the next session sees what was asked and what was checked.

# Extras (optional cookbook)

You can skip this folder. The core kit works without it.

| Skill | What it does | Needs |
|---|---|---|
| [gemini-assistant](gemini-assistant/) | Layer 1: Gemini runs narrow research errands (grounded search, one second opinion), Claude checks every lead | `GEMINI_API_KEY`; helper `ask_gemini.py` |
| [nano-banana](nano-banana/) | Pictures with Gemini's image model: facts first, references, prompt, fresh generations, the owner's OK | `GEMINI_API_KEY`; helper `nb.py` |
| [open-mind-research](open-mind-research/) | Thinking guidelines so Claude doesn't cling to early ideas or self-made rules | nothing |
| [combat-decision-bias](combat-decision-bias/) | Catch decisions locked early in long tasks, and don't over-correct when corrected | nothing |
| [peer-reviewed-research](peer-reviewed-research/) | Research that ends in a plan proposal, peer-reviewed by an agent colleague on the board first | the core kit |
| [write-report](write-report/) | Reports the owner can skim: answer first, one picture per section, honest captions | nothing |

**Helpers tested** on 17 Dec 2026 through the Vertex AI route (`GEMINI_BACKEND=vertex`): a two-turn grounded chat and one picture. The default Google AI Studio route uses the same request body but was not tested.

**Not included yet:** ask-chatgpt (Layer 1 with an OpenAI key). It ships only after it has been tested once.

Answers from any API model are leads to check, never sources.

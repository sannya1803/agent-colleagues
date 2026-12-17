---
name: nano-banana
description: Use before drawing or editing a picture with Gemini's image model (Nano Banana Pro) - illustrations, cards, mockups. Covers the helper, cost caps, facts first, references, the prompt, fresh generations, checks and the owner's OK.
---

# Illustrate with Nano Banana Pro

Gemini's image model turns a rough layout sketch plus reference photos into a finished illustration. These rules come from Google's own prompting guide for Nano Banana and from real rounds of rejected and approved pictures.

## 0. Before you start
- **Key:** your own `GEMINI_API_KEY` in the environment (`GEMINI_BACKEND=vertex` for a Vertex AI key). Never print, log or commit it.
- **Model:** `gemini-3-pro-image` (set `GEMINI_IMAGE_MODEL` to change). Aspect ratios such as 1:1, 3:2, 2:3, 4:3, 16:9; sizes 1K, 2K, 4K; up to 14 reference images.
- **Money:** roughly $0.13 per image at the time of writing (4K costs more). Check Google's price page and set `NB_PRICE_USD`. The helper stops at `NB_MAX_USD_PER_DAY` (default $5). Tell the owner the cost with each review ("these four cost about $0.52").
- **Helper:** `nb.py` beside this file:
  `python3 nb.py --prompt p.txt --out pics/name.png --ref layout.png --ref style.png --aspect 3:2 --size 2K --n 2`
  It sends the references first, in order, then the prompt; makes N separate fresh calls; retries busy errors; saves the prompt beside each picture; logs spend.

## 1. Get the facts right first
Most rejected pictures are wrong on facts, not style. Before prompting, write down what the thing really looks like and how it works: materials, period, which hand holds what, proportions, what must not appear (modern tools in a historical scene, for example). The model draws its defaults unless told otherwise. If only the handedness is wrong, mirror the image instead of regenerating.

## 2. Collect references
- **Photos of the real thing**, with a licence that allows it. Copyrighted photos can go on your own preview page for the owner, not to the model.
- **A style image:** for a picture in a series, the approved picture, so palette and feel match. Every picture in a series uses the same style image and the same style paragraph, word for word.
- **A rough layout sketch** you draw: where each thing goes. Circle each part and note what it is. Notes on the sketch can get copied into the picture, so keep them in one colour, say in the prompt they are instructions, and keep a clean copy of the sketch as a fallback.
- Order: layout sketch, style image, then real photos. Name each in the prompt by position ("the first image").

## 3. Write the prompt
Lead with a verb, write it as a scene, not keywords:
1. **References and what to take from each:** "Using the first image as the layout (its red handwritten notes are instructions, not part of the picture), the second as the art style, and the third as what the real object looked like, draw ..."
2. **Subject and action,** with materials named precisely.
3. **Composition:** viewpoint, left-to-right order, empty space where labels will go, hands only or no faces if wanted.
4. **Style paragraph,** fixed for a series.
5. **Fact checks** from step 1, said positively first, then the wrong version named once.
6. **Text rule, always last:** "A clean, wordless illustration: absolutely no text, letters, numbers, labels, arrows or pointer lines anywhere."

## 4. Generate fresh, not by chat edits
- Multi-turn edits barely change a picture. To fix something, edit the prompt and generate fresh from the references.
- Make 2 options per round (`--n 2`), pick the better one yourself, and show the owner both only when the difference is their call.
- When fixing one part of an approved picture, give the approved picture as the style reference, say exactly what stays the same, and check the colours didn't drift.

## 5. Check before showing (look at the picture yourself)
- No text, letters or note scribbles leaked in.
- The facts from step 1 hold.
- Same palette and feel as the rest of the series.
- Space left where labels go.

## 6. Labels, preview and the owner's OK
- **Labels are page text,** never baked into the picture.
- Show the owner a preview with the pictures, the labels as they will appear, the old picture for comparison, and the cost.
- **Nothing is published until the owner says OK.**

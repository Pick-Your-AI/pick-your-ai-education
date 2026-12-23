# STORY MODE — GPT-6.3 Astra video curriculum

**Version 1.0 · 18 December 2026**

An 8-week curriculum and studio playbook for video creation, editing and creative workflows with GPT-6.3 Astra.

## Files

| File | What it is |
|---|---|
| `GPT-6.3-Astra-Story-Mode-Curriculum.pdf` | The designed 24-page handbook: orientation, capability map, model comparison, 10-stage pipeline, craft deep dives, efficiency playbook, 8-week curriculum, capstone, 100-point rubric, prompts, contracts, QA kit and sources. |
| `GPT-6.3-Astra-Story-Mode-Curriculum.md` | Editable text version of the curriculum. Use this to adapt the course, copy prompts or translate. |
| `curriculum.html` | Source for the PDF. A4 pages, no external assets or dependencies. |
| `research/` | Working evidence and drafts: `evidence.md` (source pack, 35 sources), `workflow.md` (production workflow and JSON schema), `curriculum.md` (curriculum draft), `BRIEF.md` (initial brief; superseded where it conflicts with `evidence.md`). |
| `FACT-CHECK.md` | What was verified, what was corrected, and what remains uncertain. |

## The core idea

GPT-6.3 Astra is not a native video model. Its direct output is text; it reads video with `video_read`, hears audio, builds editable 3D/2D scenes in code (Blender, Three.js, FFmpeg), and can call external image/video models. It excels at code-driven worlds, motion graphics, storyboards, editing/recut, review and orchestration. It does not natively generate video, speech, or images, and it has no built-in Story mode or Cameo.

**“Story Mode” here is the production framework the curriculum builds**, not an OpenAI feature. The requested arc maps to the 10 stages: greenlight → story → storyboard → cast → previz → shoot → sound → cameo → edit → deliver. Sora's Storyboards, Cameo, Remix and Blend are retired; Sora's app ended 26 April 2026 and its API 24 September 2026. This handbook is built to survive that kind of change: the tools are interchangeable; the gates, story, consent and cut are not.

## What the course covers

- **Where Astra excels:** code-driven 3D worlds, titles/data, storyboards/previz, editing/recut, native audio/video review, orchestration, persistent work, hybrid direction.
- **Where it does not:** photoreal humans from code, native video/speech output, built-in Story mode/Cameo, frame-accurate NLE/colour/mix, legal certification.
- **What changed:** GPT-6.3 vs 6.2 vs 6.0 vs Sora 2 vs dedicated video models vs NLE; 3× usage scope; 24h persistent reasoning; 272k API price cliff; no Sora replacement.
- **Story Mode pipeline:** 10 stages, three gates, roles, artifacts and stop rules.
- **The craft:** story and storyboard; character bibles and reference packs; look-dev and preview-first rendering; routing to code/external/hybrid/real footage; audio; cameo/likeness consent; deterministic effects; cut and versions; QC and delivery.
- **Efficiency:** token/compute/credit budgets, 12 rules, prompt caching, context hygiene, batch/fast/persistent/subagent trade-offs, guardrails, cost per usable second.
- **Curriculum:** 8 weeks × (90-minute studio + 90-minute lab), two tracks (No-code Operator, Code-enabled Producer), a 4-week intensive, weekly gates, peer review, capstone menu, package requirements, 100-point rubric, quality bar and common failure modes.
- **Working documents:** six core prompts plus two bonus prompts, minimum shot list JSON, character bible, cameo release checklist, folder tree, budget guardrails and QA checklist.

## Accuracy notes

- **Astra has no native video generation.** The model page lists text/image/audio input and text output; `v1/videos`, `v1/audio/speech` and `v1/images/generations` are unsupported for `gpt-6.3-astra`. `image_generation` is a hosted tool. Pixels come from code, external models or real footage.
- **No native Story mode or Cameo.** As of 18 December 2026, no such Astra feature is documented. These were Sora-era features; Sora is retired. Negative claims are based on the docs reviewed, not a universal proof of absence.
- **Native audio/video review is a Work/Codex + API capability.** ChatGPT Work/Codex and the API (`video_read`, audio input) support it; Chat is not the video-analysis surface. Only GPT-6.3 Astra currently supports audio and video understanding in the Responses API.
- **The Solace case study is Astra-era, not 6.3-specific.** The official blog is undated and version-agnostic; a 28 Sep 2026 36kr/新智元 piece covers the same project as GPT-6 Astra. It remains the best public workflow example, not a 6.3 benchmark.
- **The “53-minute video” was a 53-minute build**, not one-shot output. The handbook corrects this; do not repeat the viral misreading.
- **3× included usage** applies to Plus/Pro/Business Standard and Premium at Standard speed, versus 6.2 Astra; not Enterprise/Edu/API. Credit rates are unchanged.
- **Codex defaults to 272k tokens** for 6.3 (configurable to 872k); the API is 1.05M. “Stay under 272k” is the API long-context pricing threshold and the Codex default, not a hard model cap.
- **Vendor examples are labeled.** Picsart/Shotstack are third-party, not OpenAI-verified; Shotstack's November 2026 tests used GPT-6, not 6.3. Prices and model availability change—re-verify before each cohort.
- **No hands-on model tests** were run for this handbook. Product claims follow OpenAI docs and the dated evidence pack; practice claims follow reporting, vendor notes and community guidance.
- **Not legal advice.** Consent, publicity, copyright and synthetic-media disclosure rules vary by jurisdiction and platform; have counsel review a commercial release.

## Rebuild the PDF

`curriculum.html` is the tracked source of the PDF. Print it again after any change:

```powershell
# Print to PDF with Chrome headless (A4, no header/footer)
& "C:\Program Files\Google\Chrome\Application\chrome.exe" `
  --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer `
  --print-to-pdf="GPT-6.3-Astra-Story-Mode-Curriculum.pdf" `
  "file:///.../pick-your-ai-education/curricula/astra-video-story-mode/curriculum.html"
```

The PDF is 24 A4 pages. The HTML is self-contained: fonts are Georgia, Segoe UI and Consolas; no images or external CSS. If you change content, watch for page overflow—the layout uses fixed A4 pages.

## QA status

- 24 pages; no blank pages; text extraction and page rendering checked.
- 20 source entries listed in the handbook; 35 in `research/evidence.md`.
- Facts checked against `research/evidence.md`; corrections integrated and recorded in `FACT-CHECK.md`.
- Visual inspection of rendered PDF pages for overflow: pages with long tables and code blocks were checked and adjusted.

## Source notes

Dated 18 December 2026. Primary sources include OpenAI Learn, the OpenAI API model page, video/audio understanding guides, persistent reasoning, model release notes, the ChatGPT/Codex help pages, the Sora discontinuation FAQ, and the Solace case study. Reporting and community sources are labeled in the handbook. Full list on p. 23 of the PDF and in `research/evidence.md`.

## License and source rights

- **License.** This folder is part of the repository and is released under its [MIT license](../../LICENSE); no separate license applies.
- **No bundled third-party material.** The handbook, `curriculum.html` and the PDF contain no third-party images, stylesheets, scripts, datasets or code. The PDF embeds only subsetted system fonts (Georgia, Segoe UI, Consolas), as Chrome's print-to-PDF does by default.
- **Quotations.** Third-party text is limited to short attributed quotations, each tied to a dated source: 20 entries in the handbook and 35 in `research/evidence.md`. Reporting, vendor and community sources are labeled as such.

---

*Independent curriculum. Not affiliated with or endorsed by OpenAI. “GPT,” “ChatGPT,” “Codex” and “Sora” are OpenAI marks.*

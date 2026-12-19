# Fact-check and QA report

**Deliverable:** `GPT-6.3-Astra-Story-Mode-Curriculum.pdf` (24 pages) and the editable Markdown.
**Date:** 18 December 2026.
**Method:** primary OpenAI documentation and Help Center pages, plus dated reporting, vendor and community sources. A separate evidence audit (`research/evidence.md`, 35 sources) was used to test the draft; the Lead integrated corrections and re-checked claims against it. No hands-on model tests were run.

## High-confidence claims verified

| Claim | Basis | Status |
|---|---|---|
| GPT-6.3 Astra released 11 Dec 2026 in ChatGPT, Codex and API; model ID `gpt-6.3-astra`. | OpenAI Learn, model page, release notes. | Verified |
| Direct input text/image/audio; direct output text; video via `video_read`; only 6.3 supports audio and video understanding in the Responses API. | Model page, video/audio guides. | Verified |
| No `v1/videos`, speech generation, transcription or image-generation endpoint on this model; `image_generation` is a hosted tool. | Model page endpoints table. | Verified |
| Pricing $8/$40 per 1M; $0.40 cached; above 272k input the whole request reprices to $16/$60; Batch 50%; Fast 2×; Ultrafast not supported on 6.3. | Model page. | Verified |
| 1.05M context; 922k max input; 128k max output; cutoff 18 May 2026. | Model page. | Verified |
| Codex defaults to 272k for 6.3 (configurable to 872k); API is 1.05M. | Models guide; model page. | Verified |
| 3× included usage vs 6.2 only on Plus/Pro/Business Standard and Premium at Standard speed; not Enterprise/Edu/API. | Agentic tools help page. | Verified |
| Persistent reasoning: API beta up to 24h, background, `clock` tool, omit reasoning effort, not with multi-agent; Codex ∞ off by default, fixed effort. | Persistent reasoning guide; long-running work. | Verified |
| Codex Ultra uses subagents; ChatGPT's top reasoning level is called Pro. | Models guide; agentic tools help. | Verified |
| Native audio/video review is Work/Codex + API, not Chat; video limits 512 MB, not Temporary Chat/Lockdown, no EKM. | ChatGPT video help; evidence audit. | Verified |
| Audio: 20 min/100 MiB per recording; 64 MiB decoded per request; ~1,200 input tokens/min; `video_read` may return partial coverage. | Audio/video guides. | Verified |
| Sora app ended 26 Apr 2026; Sora API 24 Sep 2026; no one-to-one replacement. | Sora discontinuation FAQ; deprecations page. | Verified |
| Sora's Storyboards/Cameo/Remix/Blend were Sora-era features; no Astra Story mode/Cameo documented as of 18 Dec 2026. | Sora coverage; 6.3 docs; negative claim based on reviewed docs. | Verified as documented absence; re-check |
| Solace case study is Astra-era, not a 6.3 benchmark; official blog undated/version-agnostic; 36kr/新智元 dates the same project to GPT-6 Astra. | Case study; 36kr; evidence audit. | Verified; version caveat added |
| “53-minute video” was a 53-minute build (Feng Ji's short), not one-shot output. | ETtoday; evidence audit. | Verified; corrected |
| Vendor examples: Shotstack 8s Seedance 2.0 quote ≈15.17 credits vs 10s render 0.17; Picsart up to 8 references. | Vendor posts; both third-party. | Labeled as vendor, dated; not 6.3 tests |

## Corrections applied to early drafts

1. **No native video generation:** removed any implication that Astra itself emits MP4s; clarified that `image_generation` is a hosted tool and `video_read` is a reading tool.
2. **No Story mode/Cameo:** made this the opening correction; framed Story Mode as the curriculum's production framework.
3. **Sora:** corrected dates (24 Mar notice, 26 Apr app, 24 Sep API) and removed any suggestion of an official Astra replacement.
4. **Solace case study:** labeled it Astra-era, not 6.3-specific; retained it as workflow evidence only.
5. **53-minute claim:** corrected to a 53-minute build; omitted it from marketing-style claims.
6. **3× usage:** limited to Plus/Pro/Business Standard and Premium; not Enterprise/Edu/API.
7. **Context:** distinguished Codex default 272k (configurable 872k) from API 1.05M and the 272k pricing threshold.
8. **Surfaces:** audio/video review is Work/Codex/API, not Chat; added MP4 512 MB and partial-coverage caveats.
9. **Case study attribution:** added “Astra-era” wherever the Solace project appears.
10. **Rubric consistency:** standardized the hook/premise to “first 5 seconds” across the quality bar and rubric.
11. **Hybrid definition:** clarified that code VFX/titles over live action count as hybrid, so “The Recut” capstone can meet the requirement.
12. **Video prompt wrapping/overflow:** adjusted prompt font and content so no lines/boxes cross page boundaries.

## Claims deliberately omitted or downgraded

- “25% faster”: reported, not independently verified; omitted.
- “18M views”: reported; omitted.
- “53-minute one-shot film”: corrected and not used as a capability claim.
- “LVBench 89.5→90.6 / $5.11→$0.26”: relayed from a launch-post chart, not independent; omitted.
- “Astra beats dedicated video models”: not supported; handbook treats engine choice as fit-dependent.
- “Picsart/Shotstack are OpenAI-verified”: false/unsupported; labeled third-party.

## Remaining uncertainty

- **Case study date/author:** the official blog is undated and version-agnostic; the 36kr attribution to GPT-6 Astra is reporting. The handbook labels it Astra-era.
- **Persistent mode in Codex CLI/IDE:** docs describe desktop ∞ and API beta; CLI docs describe `/goal`. The handbook says “Codex ∞” and “API beta”; it does not claim CLI persistent mode.
- **Video understanding for Edu:** Help Center video support lists Plus/Pro/Business/Enterprise, not Edu; the handbook does not claim Edu.
- **Picsart 8-reference/5-thinking-level limits:** vendor-side; not verified as API-wide. The handbook does not rely on those numbers for a core claim.
- **API hosted video size/duration:** 512 MB is ChatGPT-specific; API limits remain less clear. The handbook labels the 512 MB limit as ChatGPT and gives the audio limits from the API guide.
- **Negative claims:** “no Story mode/Cameo/native video” are based on the docs reviewed as of 18 Dec 2026; re-check before each cohort.
- **Vendor prices/models:** change quickly; dated and caveated.
- **Legal/consent:** production policy, not legal advice; counsel should review a commercial release.

## QA

- **PDF:** 24 A4 pages; no blank pages; 595 × 842 pt; text extraction succeeded; all pages rendered to PNG for inspection.
- **Layout:** pages with dense tables/code (6, 8, 10, 11, 12, 13–18, 19–24) were checked for overflow and adjusted; no page content crosses the footer.
- **TOC:** page numbers updated to the final 24-page structure (19–20 prompts; 21 contracts; 22 delivery kit; 23 sources; 24 rules).
- **Markdown:** follows the same structure and corrections; includes all six core prompts plus two bonus prompts.
- **Sources:** 20 source entries in the handbook (S1–S20; some bundle two pages); 35 in `research/evidence.md`; access date 18 Dec 2026.

*Independent curriculum; not affiliated with or endorsed by OpenAI. This is a verification report, not a legal review.*

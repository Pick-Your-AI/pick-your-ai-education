# Story Mode on GPT-6.3 Astra — production workflow, templates, and efficiency playbook

*Research deliverable, 18 Dec 2026. "Story Mode" is the production framework this curriculum builds, not a native Astra feature.*

## 0. What Story Mode is here

Story Mode is a ten-stage method that runs on GPT-6.3 Astra. Astra is director, writer, programmer and reviewer; it does not emit video pixels. Its API takes text, image and audio input and returns text only; there is no video, image or speech generation endpoint (a separate hosted image_generation tool exists). Pictures come from code Astra writes, image/video models via MCP, or real footage. A 1.05M-token context, `video_read` and audio understanding let Astra plan, script, inspect renders and review cuts.[1][2][3]

The arc maps as: story mode = stages 1–2; storyboard = 3; characters = 4; full video = 5–6; audio = 7; cameo = 8; effects and cut = 9; delivery = 10. Sora's storyboard, cameo and stitching were Sora-app features; it shut down (web/app 26 Apr 2026, API 24 Sep 2026) and Astra has no story mode or cameo.[7][12][13]

## 1. The ten stages

Each stage: **Inputs · Astra's role · Tools · Deliverable · Gate · Failures · Cost/time.**

**S1 Greenlight.** *Inputs:* one-page brief (platform, runtime, budget, rights, red lines). *Astra:* probe it, propose 2–3 concepts, route each scene, estimate cost. *Tools:* ChatGPT/Codex, web_search; no paid generation. *Deliverable:* memo — logline, must-hit beats, tool plan, consent flags, budget. *Gate:* a stranger can repeat the concept; route and budget approved; no unconsented likeness. *Fails:* tool-first briefs, vague audience, optimistic budget. *Cost/time:* 1–2 h; tokens only.

**S2 Story & beat sheet.** *Inputs:* greenlight memo. *Astra:* beat sheet and script timed to target seconds; flag photoreal-human/footage needs; temp VO lines. *Tools:* text only. *Deliverable:* beats.json, script v1, VO timing. *Gate:* beats fit runtime (one per 4–8 s; VO 2.5–3 words/s); works as text; shootable. *Fails:* unfilmable beats, no duration math, unsourced claims. *Cost/time:* 2–4 h; text tokens; Batch for variants.

**S3 Storyboard & shot list.** *Inputs:* locked script, style refs. *Astra:* beats → shots.json (schema below); one panel prompt per shot; panels via hosted image_generation or an image MCP; coverage check. *Tools:* image_generation; Picsart MCP optional; ImageMagick/FFmpeg. *Deliverable:* shots.json, panels, contact sheet. *Gate:* every beat has ≥1 shot; runtime ±10%; panels show subject, action, camera; no generated text. *Fails:* gibberish panel text, wardrobe drift, coverage gaps. *Cost/time:* 3–6 h; image credits; no video credits.[9]

**S4 Character bible & reference packs.** *Inputs:* script, panels. *Astra:* write the bible; generate turnarounds, expressions, wardrobe; five-shot consistency test; Blender/Three.js assets for the code route. *Tools:* image models, Blender, asset library. *Deliverable:* character_bible.md, refs with hashes, seeds, 3D assets, releases. *Gate:* three renders match face, hair, costume, palette; owner signs off; no real person without a release. *Fails:* drift, costume changes, copyrighted characters. *Cost/time:* 4–8 h; image credits; 3D adds compute and iteration tokens.

**S5 Look-dev & animatic (Passes 1–2).** *Inputs:* shots.json, refs, temp VO. *Astra:* author scene and camera code; 720p animatic; 2–3 look stills per look; collect notes. *Tools:* Blender headless (Cycles + AgX), Three.js, FFmpeg, video_read. *Deliverable:* animatic_v1.mp4, look stills, notes, updated shots.json. *Gate:* timing, cameras, coverage work; look approved on stills; external shots quoted with a fallback. *Fails:* skipping the animatic; judging light on 32-sample frames; camera clipping; fixing story in post. *Cost/time:* 1–2 days; low render cost; tokens dominate.

**S6 Shot production (Pass 3).** *Inputs:* approved animatic, stills, prompt refs. *Astra:* write prompts, drive code renders, call external video models, review outputs, log seed/model/version. *Tools:* Blender/Cycles, Three.js, Remotion/FFmpeg/GLSL; Picsart/Shotstack MCP; video_read. *Deliverable:* per-shot masters, manifest (route/seed/model/credit cost), alternates. *Gate:* action and camera match the panel; identity holds; no obvious artifacts; within cap; retries ≤3. *Fails:* identity drift, limb morphing, clips shorter than needed, wrong aspect/fps, unclear model licence. *Cost/time:* 2–5 days; code = compute; external video = main credit line.[8]

**S7 Audio.** *Inputs:* script, locked timing. *Astra:* VO direction, cue sheet and synthesis code; run TTS/music/SFX; align; mix. *Tools:* external TTS, CMU Flite/Piper, FluidSynth with licensed soundfont, samples, FFmpeg loudnorm, audio understanding. *Deliverable:* stems, mix, cue sheet with licence IDs, captions. *Gate:* intelligible, on-brand VO; no clipping; documented loudness; sync drift ≤1–2 frames; all licensed; no voice clone without release. *Fails:* unlicensed music, music over VO, drift, cheap TTS, missing audio in video_read (coverage unknown). *Cost/time:* 1–2 days; TTS, licences, mix hours.[3][10]

**S8 Cameo / likeness insert.** *Inputs:* signed release(s), refs, shot list. *Astra:* plan inserts, identity-locked prompts, disclosure check; external image/video model or 3D avatar; composite, label. *Tools:* external MCP model, Blender avatar, compositor. *Deliverable:* consented inserts, release, disclosure text, a cut without the cameo. *Gate:* release on file; consenter approves; disclosure present; no voice cloning; no public-figure impersonation; guardian consent for minors. *Fails:* photo with no release, assuming a Sora cameo exists, voice cloning, unremovable uploads. *Cost/time:* 4–8 h plus retakes; per-clip credits.

**S9 Effects, titles, captions, cut.** *Inputs:* shot masters, mix, caption text, style guide. *Astra:* EDL plus deterministic title, caption, transition and effect code; versions; sync check. *Tools:* FFmpeg, Remotion, Blender compositor, GLSL, OTIO/EDL. *Deliverable:* picture lock, EDL, captions, version log. *Gate:* text legible at delivery size; captions in safe area; cuts motivated; generative effects licensed and never text; runtime ±3%. *Fails:* clipped captions, flashing, "AI-looking" transitions, lost versions. *Cost/time:* 1–3 days; tokens and compute; no credits if deterministic.

**S10 QC, delivery, archive.** *Inputs:* locked cut, platform specs. *Astra:* deterministic checks plus video_read review; export; archive. *Tools:* ffprobe, FFmpeg, loudness meter, video_read, hashing. *Deliverable:* masters, platform cuts, SRT/VTT, thumbnails, metadata, hashed manifest, QC report. *Gate:* checklist pass; coverage confirmed; loudness/true peak; sync; captions; consents; archive. *Fails:* wrong master, missing release, unverified claims, stale cut. *Cost/time:* 0.5–1 day; video_read bills frames/audio, no separate fee.[3]

## 2. Shot production routing

- **Code-rendered (Blender/Cycles, Three.js, 2D/motion graphics).** Choose for objects consistent across angles, product/architecture/diagram shots, stylised worlds, long camera moves, titles and motion graphics. Exact camera, physical consistency, reusable assets, no per-clip credit; costs are compute, iteration tokens and modelling skill; risk is "CG plastic"; weak for organic realism, crowds and performance.
- **External generative image/video via MCP.** Choose for photoreal b-roll, one-off vistas, stylised 2D art, crowds and photoreal humans. Credits per image/clip/second; less control; vendor caps vary (4–15 s for Seedance 2.0, Nov 2026); identity drifts; availability changes. Third-party, not OpenAI-verified; quote first.[8][9]
- **Hybrid.** Generate a still or hero element and animate/composite it in code; drop a generated plate into a code scene; put a generated actor into a code environment; add code VFX to real footage. Astra-made shorts combine reference images with a custom animation engine and code-mixed audio.[10]
- **Real footage.** Use when the actual person, product or event must be shown truthfully. Get releases and music/voice rights before the edit.

**Rule of thumb:** re-shootable from another angle → code it. Photoreal human → external video or real footage. One-off organic texture → generate and composite. **Astra's code route cannot deliver photoreal actors**; code humans read as CG, fine for stylised characters only.

## 3. Character consistency

Use one canonical **character bible** (template below) and a **reference pack**: front, three-quarter, side and back turnarounds; expression sheet; hands; signature prop; wardrobe; palette; flat grey, neutral light, no text. Lock each shot to approved references, record seed and model version per generation, and re-lock after any costume change. For the code route, make the character a **3D asset** (mesh, rig, materials, textures) so consistency is exact; a reusable asset beats any seed. Picsart accepts up to 8 reference images; other vendors vary.[9]

Test before scaling: the same character in five poses/angles, compared on face, hair, skin tone, costume silhouette and palette. If the test fails, fix the bible or references, not the prompt. Limitations: no model guarantees identity; profiles and back views drift; references leak style; costume text and logos corrupt; hair, hands and jewellery change; regeneration is not bit-reproducible even with the same seed. Session state is not a reliable identity store; the bible and reference hashes are the memory.

## 4. Cameo and likeness

There is no Astra "Cameo". Sora 2's Cameo and character cameos lived in the Sora app, discontinued with Sora.[7][12] Do not promise a native feature. Routes:

1. **Consented reference-image character** — the likeness owner signs a release; approved photos become a reference pack; an external image/video model with reference locking renders; Astra writes prompts, tests, checks and composites.
2. **3D avatar** — an approved stylised Blender/Three.js avatar; controlled, reusable, clearly non-photoreal.

Rules: written consent covering purpose, media, territory, term, editing and AI processing; consenter review of the final likeness; AI disclosure in the video and description; no voice cloning without a separate voice release (Astra has no speech or transcription endpoint); no public-figure impersonation; guardian consent for minors; keep an alternate cut for withdrawal; check platform policy and local right-of-publicity/transparency rules. Production standard, not legal advice.

## 5. Audio

Astra's native strength is **hearing**: audio input plus `video_read` let it analyse speech, music, ambient sound, tone, overlapping speakers and audio-picture sync. Use that for review ("does narration match each step?", "where does the VO drift?"), not synthesis; no speech-generation or transcription endpoints exist.[2][3]

Production: **TTS** via a voice vendor or open engines (CMU Flite, Piper suit scratch lines); **music** via code synthesis (FluidSynth + licensed soundfont), a generative music model, or a licensed library; **SFX** via code, a generative model or licensed libraries. A community example used Flite narration, FluidSynth score and code-rendered captions, packaged with FFmpeg.[10] Lock VO first; cut picture and build the animatic to it. Mix to a documented target (e.g., −14 LUFS integrated and −1 dBTP for web; −23 LUFS for EBU broadcast), keep dialogue dominant, check intelligibility. Log each asset: source, licence ID, URL, date, scope, voice-consent file. No soundalike music, no cloned voice without consent, no unlicensed soundfont.

## 6. Effects and cut

**Deterministic first.** Titles, lower thirds, captions, transitions, speed ramps, colour, compositing and VFX overlays are code: FFmpeg, Remotion, GLSL, Three.js, Blender's compositor — repeatable, versionable, cheap, exact. Text rendered in-model is a quality risk; keep all text in code. Use generative effects only for organic elements (smoke, fire, magic, morphs) where a licensed model earns its cost, and never for text or legal disclosures. Assemble via **EDL/OTIO**; store the EDL, project, fonts, LUTs and captions with the picture. Version cuts as `cut_vNN`; never overwrite an approved cut. Captions in SRT/VTT, burned in only where the platform needs it.

Final review is two-layered: deterministic checks (spec, runtime, black/frozen frames, loudness, caption timing) and a **`video_read` review** with explicit questions and time ranges. A read may return only audio or frames even when both were requested; missing output means unknown coverage. Ask what was actually read; pair each finding with a timestamp and a fix. Keep the original for follow-up reads.[3]

## 7. Efficiency and cost

**Three meters.** *Tokens*: $8/M input, $0.40/M cached, $40/M output; above 272k input tokens the whole request reprices to $16/$60 (cached $0.80). Cache writes cost $10/M (30-min) or $20/M (12-hour). Batch is half price, Fast is 2×; Ultrafast is unsupported.[2][5] *Compute*: Blender/FFmpeg render time or cloud GPU. *Credits*: images, clips, TTS, stock — e.g., 15.17 credits for an 8 s 720p Seedance 2.0 clip versus 0.17 credits for a 10 s render.[8] Budget all three; AI-clip films are credit-dominated.

**Three passes.** Pass 1: full 720p animatic, 32 samples or a fast engine, temp audio, every shot, no fine materials. Pass 2: 2–3 look stills per shot at 1080p, 64–128 samples; fix lighting, materials, continuity; no sequence re-render. Pass 3: final on approved shots only (1080p/4K, 128–256 samples, denoised). Community guidance, not an OpenAI rule.[11] The case study shows the discipline: previews reviewed first, then a 30 s, 900-frame Cycles tour at 1080p.[6]

**Caching and context.** Stable first (instructions, character bible, style guide, shot schema, tool definitions), changing per-shot tasks last. Cache the prefix; Astra reads cached input at 0.05×. Use 30-min TTL for active sessions, 12-hour only for all-day reuse; measure `cached_tokens` and `cache_write_tokens`. Keep requests under 272k; instead of the whole film, use per-stage or per-shot context packs and summaries.

**Batch, Fast, persistent, parallel.** Send non-urgent work to Batch at half price: prompt variants, translations, draft scripts, caption QA. Avoid Fast unless deadline-bound. Persistent mode (Codex ∞, or `reasoning.experimental.persistent.deadline: "24h"` with background + `clock`) suits one long iterate-and-verify job with clear acceptance criteria; it can use substantially more tokens, is beta, and is not supported with multi-agent. Parallel subagents (Codex Ultra) split independent shots, looks or research; give each a context pack and budget, keep writes disjoint, merge through a lead. Don't combine persistent and multi-agent in one API request.[4][2]

**Reuse, don't re-render.** Keep a character/prop/set library; reuse camera rigs, LUTs, title and caption styles, sound beds, templates. Re-render only changed shots or frame ranges; use render layers, adaptive sampling, denoising; proxies for review.

**Guardrails:** see 8.6.

## 8. Artifacts

### 8.1 Shot-list JSON schema

```json
{"$schema":"https://json-schema.org/draft/2020-12/schema","type":"object","required":["project","version","format","shots"],"properties":{"project":{"type":"string"},"version":{"type":"string"},"format":{"type":"object","required":["width","height","fps"],"properties":{"width":{"type":"integer"},"height":{"type":"integer"},"fps":{"type":"integer"}}},"shots":{"type":"array","items":{"$ref":"#/$defs/shot"}}},"$defs":{"shot":{"type":"object","required":["shot_id","beat","order","duration_sec","action","camera","route","status"],"properties":{"shot_id":{"type":"string","pattern":"^S\\d{2}_\\d{2,3}[a-z]?$"},"scene":{"type":"string"},"beat":{"type":"string"},"order":{"type":"integer"},"duration_sec":{"type":"number","minimum":0.5,"maximum":30},"action":{"type":"string"},"camera":{"type":"object","required":["framing","movement"],"properties":{"framing":{"type":"string"},"movement":{"type":"string"},"lens_mm":{"type":"number"},"height_m":{"type":"number"}}},"characters":{"type":"array","items":{"type":"string"}},"continuity":{"type":"object","properties":{"wardrobe":{"type":"string"},"props":{"type":"array","items":{"type":"string"}},"lighting":{"type":"string"}}},"audio":{"type":"object","properties":{"vo":{"type":"string"},"music_cue":{"type":"string"},"sfx":{"type":"array","items":{"type":"string"}}}},"route":{"enum":["code_3d","code_2d","external_image","external_video","real_footage","hybrid"]},"tool":{"type":"string"},"prompt_ref":{"type":"string"},"references":{"type":"array","items":{"type":"string"}},"seed":{"type":["integer","string","null"]},"asset_version":{"type":"string"},"status":{"enum":["planned","panel","animatic","approved","rendered","qc_pass","rejected"]},"retries":{"type":"integer"},"cost":{"type":"object","properties":{"credits":{"type":"number"},"usd":{"type":"number"}}},"acceptance":{"type":"array","items":{"type":"string"}}}}}}
```

### 8.2 Character-bible template

```markdown
# Character Bible — NAME (role, vNN)
Story: want / fear / arc. Pronouns, age band, species.
Look: build, face, skin, eyes, hair, marks; three hex palette values.
Wardrobe A/B: pieces, materials, wear; signature props.
Motion & voice: posture, walk, gestures, accent, pace; TTS voice ID or actor.
References: refs/NAME/{front,side,3q,back,expr_*,wardrobe_*,prop_*}.png, palette.png.
Lock: seed(s), model + version, approved hashes, prompt_ref, 3D asset path.
Never change: face shape, hair, eye colour, silhouette, palette.
Rights: real person? release file, scope, expiry, voice licence, disclosure text.
```

### 8.3 Six reusable prompt templates

**T1 — Greenlight and routing**
> Producer hat. Brief: `<brief>`; audience, platform, runtime, budget, constraints: `<...>`. Return logline; three concepts; must-hit beats; red lines; consent flags; per-scene route (code-rendered, external MCP, real footage) with rationale and cost driver. Flag shots needing a photoreal human or real likeness. Generate nothing yet.

**T2 — Beat sheet to shot list and panels**
> Turn the approved beat sheet into beats.json, then shots.json per shot-list.schema.json: framing, movement, lens, characters, continuity, audio, route, acceptance test. Runtime `<sec>` ±5%; every beat maps to ≥1 shot. Then one panel prompt per shot: 16:9, style refs/`<style>.png`, subject + action + setting + camera, no legible text or logos. List hard shots and cheaper routes.

**T3 — Character lock**
> Build `<NAME>`'s reference pack from character-bible.md: full-body front, three-quarter, side, back on flat grey; expressions (neutral, joy, anger, fear); hands, signature prop, wardrobe. Keep proportions, costume and palette identical in every panel; leave label space. State seed, model/version, deviations. This pack is the single reference authority.

**T4 — Animatic and look-dev (Passes 1–2)**
> Blender headless (Cycles + AgX) via bpy: build `<scene>` from `<spec>`; keep assets and .blend backups in `<path>`. Pass 1: every shot at 720p/32 samples, temp VO, draft materials; animatic only. Pass 2: 2–3 stills per shot (1080p, 64–128 samples) for lighting, material, continuity; do not re-render the sequence. Stop for approval. Pass 3: `<final spec>`. Check camera clipping and geometry; log samples, render time, paths.

**T5 — External shot through MCP**
> Use `<MCP server>` and `<vendor/model>` to generate shot `<id>`: `<action>`; camera `<...>`; `<duration>`s, `<aspect>`, `<fps>`. References: `<approved refs, within vendor limit>`. Match the character sheet, style frame, costume, palette; exclude `<artifacts>`. Quote first; cap `<N>` credits per attempt, three attempts. Return clip, quote, seed, model version, variance note.

**T6 — Cut and video_read QC**
> Assemble the cut per shots.json and cue_sheet.md; deterministic titles, captions, transitions only; target `<loudness>`; export `<spec>`. Then review with video_read: (a) does each shot's action and camera match its panel, (b) where does narration desync from picture, (c) any garbled text, morphing, clipping, flashing? Give timestamped issues and fixes. State what was actually read; flag incomplete coverage.

### 8.4 QA checklist

- **Story:** hook in the first 3 s; every beat present; ending lands; claims sourced.
- **Picture:** shots match panels; no clipping, morphing or seams; consistent grade.
- **Characters:** identity and costume match refs; cameo consented and labelled; no unauthorised real people.
- **Audio:** VO intelligible; music under VO; target loudness; no clipping; sync checked; licences logged.
- **Text:** legible at phone size, in safe areas, correctly spelled and timed.
- **Technical:** resolution/fps/codec/colour, runtime, channels, caption sidecars; no black or frozen frames; video_read coverage confirmed.
- **Rights:** releases, licences, AI disclosure, platform policy; no public-figure impersonation; voice consent.

### 8.5 Folder and versioning tree

```text
film-<slug>/
  00_greenlight/   brief.md, greenlight.md, budget.csv
  01_story/        beats.json, script_v1.md, vo_timing.csv
  02_storyboard/   shots.json, panels/S03_01.png, contact_sheet.png
  03_characters/   character_bible.md, refs/<NAME>/*, 3d/<NAME>/*
  04_lookdev/      animatic_v1.mp4, stills/<shot_id>/look_v1.png, notes.md
  05_shots/        <shot_id>/v01/*, v02/*, manifest.csv
  06_audio/        vo/, music/, sfx/, mix/, cue_sheet.md, licenses.csv
  07_cameo/        release.pdf, refs/, inserts/, no_cameo_note.md
  08_edit/         project.otio, titles/, captions/, cut_v01.mp4 ...
  09_delivery/     master_1080p.mp4, master_4k.mp4, platform/, captions/,
                   thumbnails/, manifest.sha256, qc.md
  _archive/        superseded versions, with a changelog
```

Rules: increment `vNN`; never overwrite; name cuts `cut_vNN`; store prompt/seed/model refs in the shot manifest; the delivery folder contains only hashed, approved files.

### 8.6 Cost guardrails

| Guardrail | Rule |
|---|---|
| Film cap | total tokens + compute + credits; approved at S1 |
| Stage cap | per-stage share; re-approve on overrun |
| Per-shot cap | credits and retries (max 3), enforced at S6 |
| Approval | written OK above a credit/token amount |
| Quote-first | no external generation without a quote |
| Contingency | 20% |
| Stop rule | three failures, or cost per finished second over X |
| Logging | model, prompt hash, seed, credits, timestamp |

## Sources

[1] OpenAI, GPT-6.3 Astra (11 Dec 2026): https://learn.chatgpt.com/docs/whats-new/gpt-63-astra
[2] OpenAI API, GPT-6.3 Astra: https://developers.openai.com/api/docs/models/gpt-6.3-astra
[3] OpenAI API, Video understanding: https://developers.openai.com/api/docs/guides/tools-video-understanding
[4] OpenAI API, Persistent reasoning: https://developers.openai.com/api/docs/guides/persistent-reasoning
[5] OpenAI API, Prompt caching: https://developers.openai.com/api/docs/guides/prompt-caching
[6] OpenAI, Architectural visualization with Astra: https://learn.chatgpt.com/blog/architectural-visualization-with-astra
[7] OpenAI Help Center, Sora discontinuation: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
[8] Shotstack, Can ChatGPT make videos? (16 Nov 2026): https://shotstack.io/learn/can-chatgpt-make-videos/
[9] Picsart, Astra in Picsart MCP (15 Dec 2026): https://picsart.com/blog/gpt-6-3-astra-in-picsart/
[10] Simon Willison, Astra video/3D (13 Dec 2026): https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
[11] Huawei Cloud community, Astra video guide (16 Dec 2026): https://bbs.huaweicloud.com/blogs/564742
[12] Engadget, character cameos (30 Oct 2025): https://www.engadget.com/ai/openais-character-cameos-will-let-you-put-pets-and-original-personas-in-sora-videos-123043189.html
[13] OpenAI API, Deprecations: https://developers.openai.com/api/docs/deprecations

*All sources accessed 18 Dec 2026.*

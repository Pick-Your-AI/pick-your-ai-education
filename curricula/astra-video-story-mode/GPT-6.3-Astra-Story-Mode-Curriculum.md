# STORY MODE

## Directing GPT-6.3 Astra from storyboard to final cut

**An 8-week curriculum and studio playbook for video creation, editing and creative workflows.**

Version 1.0 · 18 December 2026 · Companion to the 24-page PDF handbook.

---

## The 30-second answer

GPT-6.3 Astra is not a camera. It is a reasoning model that plans, writes and runs code, builds editable 3D worlds, calls tools, and **watches and listens to what it makes**.

Its native input is text, images and audio; its direct output is text. Video is read through the `video_read` tool, audio can be sent directly, and image generation is a hosted tool. There is no `v1/videos` endpoint, no speech endpoint, and no native video or image output. The model plans, codes, directs and reviews; pixels come from code it writes (Blender, Three.js, FFmpeg), from external image/video models, or from real footage.

**“Story mode” and “Cameo” are not native Astra features.** They are the names of a production pipeline you build. The features people remember—Storyboards, Cameo, Remix, Blend—belonged to Sora, which OpenAI discontinued in 2026. As of 18 December 2026, no Astra Story mode or Cameo is documented.

This curriculum teaches the pipeline and the judgment: **story → board → cast → previz → shoot → sound → cameo/likeness → edit → deliver**. Astra is the showrunner, technical director and reviewer; other tools are the camera, the performers and the mixer. If those tools change, the skills remain.

> **The correction that saves the course:** do not teach a “Story mode” button. Teach the 10-stage pipeline; the button was Sora’s, and it is gone.

### How to use it: the first 90 minutes

1. **Open ChatGPT Work or Codex; select GPT-6.3 Astra.** For a long build in Codex, turn on Persistent mode (∞); in Work, state the outcome, constraints and finish line.
2. **Attach two or three references and paste the T1 Producer prompt** (Section 8). Ask for a plan, route and budget—not pixels.
3. **Approve the plan; build the board; run one 8-second board-to-shot test.** Review it with your own eyes and with `video_read`.
4. **If the shot needs a real person, stop and choose:** real footage or an external reference-based video model with consent. Astra’s code route cannot produce photoreal actors.
5. **Set a hard cap and a stop rule before any external generation.** Log model, prompt, seed, credits and licence; quote first, cap retries at three.

---

## 1. Where Astra actually excels

Astra is strongest when the work is a **system**: a story that can be mapped, a world that can be coded, a cut that can be tested, and a film that can be watched and heard.

| Strength | Why it wins | Best-fit work |
|---|---|---|
| **Editable 3D worlds** | Blender/Cycles or Three.js; exact cameras, physical scale, reusable scenes; a new angle is a re-render, not a re-roll. | Architecture, product films, dioramas, tech explainers, stylised worlds. |
| **Motion graphics & data** | Text, charts, lower thirds and transitions in code; exact typography; repeatable; no garbled generated lettering. | Brand-safe titles, explainers, data stories, social graphics. |
| **Storyboards & previz** | Script → beats → panels → animatic; 6.3 is claimed to follow storyboards more closely and give finer pacing/shot control. | Pitch boards, animatics, look-dev, commercial previz. |
| **Editing & recut** | Reads footage and audio; finds moments; proposes a rough cut; assembles with FFmpeg, EDL/OTIO or an editor. | Trailers, interviews, social cutdowns, versioning. |
| **Review & QC** | Native audio/video understanding; timecoded notes; continuity, sync and “does the narration match the step?” review. | Final QC, version comparison, accessibility checks. |
| **Orchestration** | Writes prompt packs, routes shots, quotes and caps external models, logs what made what. | Hybrid productions; vendor and budget management. |
| **Long-running iteration** | Persistent mode can work for hours (API beta up to 24h), inspect a render, adjust and try again. | Lighting passes, world-building, multi-shot assembly. |
| **Hybrid direction** | Generated stills/plates + custom animation; real footage + code VFX; one scene, many formats. | When no single engine is enough. |

**Surface note.** Native audio/video review is a **ChatGPT Work/Codex** and API (`video_read`) capability—not a Chat feature. Image creation is a hosted `image_generation` tool using OpenAI image models; it is not Astra’s output modality.

### What it will not do

- Emit an MP4, image or voice as native model output. There is no `v1/videos` endpoint for this model.
- Offer a built-in **Story mode**, **Storyboards** button or **Cameo** feature.
- Deliver a photoreal human performance or actor likeness through code. Code-built humans read as CG; fine for stylised characters, wrong for testimony.
- Clone a voice or generate speech. Audio output is external; the model can hear.
- Replace a frame-accurate NLE, colourist and mixer. It can write the edit; humans finish the craft.
- Certify a design as safe, legal or buildable. Its 3D checks are not engineering certification.

### The routing rule

> **If it must survive another camera angle, code it. If it must look like a real person, shoot it or buy it. If it must feel right, cut it.**

OpenAI lists video and animation among “where it shines”: movement more natural, scenes closer to the storyboard, finer pacing and shot detail. Those claims are qualitative; the docs reviewed publish no video benchmark. Treat them as a direction to test in your own genre, not a guarantee.

---

## 2. What changed since 6.2—and since Sora

6.3 is not a new video model. It is the first Astra that can **watch and listen** to its own output and stay with a task for hours. That changes the workflow; it does not add a camera.

**Timeline.** 30 Sep 2025 Sora 2 launches · 24 Mar 2026 Sora deprecation notice · 26 Apr 2026 Sora app ends · 3 Sep 2026 GPT-6 Astra · 24 Sep 2026 Sora API ends · 17 Nov 2026 GPT-6.2 Astra · 11 Dec 2026 GPT-6.3 Astra. OpenAI lists no one-to-one Sora replacement.

| Model / tool | Input → output | Video & audio | Price / status | Best for |
|---|---|---|---|---|
| **GPT-6.3 Astra** | Text, image, audio → text | Reads video with `video_read`; hears audio; no pixel/speech output | $8 / $40 per 1M tokens; active | End-to-end production, code-rendered worlds, review, orchestration |
| **GPT-6.2 Astra** | Text, image → text | No audio/video input; no `video_read`; no persistent mode | $8 / $40; active | Prior coding/research workflows; rare speed reasons |
| **GPT-6 Astra** | Text, image → text | No native audio/video; computer use | $10 / $50; active | General computer use; legacy workflows |
| **Sora 2 / Sora app** | Text/image → video with synced audio | Native video/audio; storyboards, cameos, remix | Retired 26 Apr / 24 Sep 2026 | Direct generative footage; the features people miss |
| **Dedicated video models** (e.g. Veo 3.1, Seedance 2.0/2.5, Kling 4.0, Wan 3.0 Prime, MiniMax H3—verify) | Text/image/reference → video clips | Direct pixels; some with audio | Per clip/second; outside OpenAI API | Photoreal b-roll, people, organic motion, one-off vistas |
| **Traditional NLE** | Footage/audio → edited film | No generation; precise edit, colour, mix | Software / subscription | Frame-accurate finishing; collaboration |

### Five shifts that matter

1. **From prompt-to-pixel lottery to a code-driven world.** Editable assets, exact cameras, re-shootable scenes. No single “best take” to gamble on.
2. **From text-only feedback to native audio/video review.** 6.3 is the only Astra in the Responses API with `video_read` and audio understanding. It can judge motion, tone, sync and “does this cut work?”
3. **From a short session to persistent work.** Up to 24h in the API beta and an ∞ mode in Codex; iteration can happen without a new prompt. Budget it.
4. **From Sora’s buttons to a pipeline.** Storyboards, Cameo, Remix, Blend and Loop were Sora-era features. There is no one-to-one replacement; you build the pipeline with tools.
5. **From model quality to system quality.** Routing, gates, licences and cost logs now matter as much as the base model.

### Do not claim

- “Astra generated this video.” It planned, coded, directed and/or reviewed; pixels came from tools or footage.
- “Astra has Story mode / Cameo.” No such feature is documented as of 18 Dec 2026.
- “Astra replaced Sora.” OpenAI lists no one-to-one replacement.
- “53-minute video, one shot.” The reported case was a 53-minute **build**; the output was a short. Do not generalize it.
- “The Solace case study proves 6.3.” It is an Astra-era project, not a 6.3 benchmark.
- “3× usage on every plan.” Plus/Pro/Business Standard and Premium only; not Enterprise/Edu/API.
- “6.2/6.0 can’t make video.” They can code-render; they lack 6.3’s native review and persistent mode.

**One number to watch:** the API long-context threshold is **272k input tokens**; above it, the whole request reprices to $16/$60 (cached $0.80). Codex defaults to 272k for 6.3 (configurable to 872k); the API is 1.05M. Keep stage contexts lean; cache what is stable.

---

## 3. Story Mode: the 10-stage pipeline

Story Mode is the production framework this curriculum builds. It turns the requested arc—story → storyboard → characters → full video → audio → cameo → effects → cut—into ten stages with named artifacts and stop rules.

| Stage | What “done” looks like | Astra’s job | Gate |
|---|---|---|---|
| **S1 Greenlight** | One-page brief: logline, audience, platform, runtime, route, budget, red lines. | Probe the brief; propose 2–3 concepts; choose a route; estimate tokens, compute, credits. | A stranger can repeat the concept; route and budget approved. |
| **S2 Story** | `beats.json`, script, VO timing sheet. | Write the beat sheet and script; mark unfilmable beats and photoreal-human needs; time the VO. | Story works as text; timings fit the target. |
| **S3 Storyboard** | `shots.json`, panels, contact sheet. | Convert beats to shots; write a panel prompt per shot; check coverage and duration. | Every beat has a shot; runtime within ±10%; each shot routed. |
| **S4 Cast** | Character bible, reference pack, releases, 3D assets. | Write the bible; generate turnarounds; run a consistency test; build or lock the 3D asset. | Three renders match; a real likeness has a signed release. |
| **S5 Previz** | Animatic, 2–3 look stills, notes, updated shot list. | Author animatic code/cameras; render 720p; collect notes; produce stills for look approval. | Timing and coverage work; look approved on stills. |
| **S6 Shoot** | Per-shot masters; manifest with route, seed, model, version, credit cost. | Write prompts; drive code renders; call external models; review each output; log alternatives. | Action and camera match the panel; identity holds; artifacts acceptable; retries ≤3. |
| **S7 Sound** | VO, music and SFX stems; mix; cue sheet; captions. | Write VO direction and cue sheet; run TTS or record; align; mix; review with audio understanding. | Intelligible; music under voice; no clipping; licences/consents logged. |
| **S8 Cameo** | Consented insert, release file, disclosure text, alternate cut. | Plan the likeness pass; write identity-locked prompts or build avatar; check disclosure. | Release on file; consenter approves; label present; no public-figure impersonation. |
| **S9 Edit** | Picture lock, EDL/OTIO, title/caption files, version log. | Write the edit; deterministic titles, captions, transitions; assemble versions; review. | Text legible at phone size; cuts motivated; runtime within ±3%. |
| **S10 Deliver** | Masters, platform cuts, SRT/VTT, thumbnails, manifest, QC report. | Run deterministic checks and a targeted `video_read`; export; archive. | Checklist pass; coverage confirmed; rights and cost receipts filed. |

**The three gates.** Gate A (story & board, after S3): no expensive pixels until the board is signed. Gate B (look & animatic, after S5): approve the look on stills, the timing on the animatic. Gate C (finish & QC, after S9): watch, listen, check rights, then export.

**Who does what.** You direct and approve; Astra drafts, codes and reviews; external models deliver photoreal pixels; humans finish the colour, mix and final listen.

---

## 4. The craft, stage by stage

### 4.1 Story and storyboard (S1–S3)

**The storyboard is the contract.** Generate nothing expensive until it is signed—and make every panel answer a production question.

- **Greenlight:** audience, platform, runtime, pitch, must-hit beats, red lines, route, budget.
- **Beat math:** 60–90 seconds, 8–12 beats, one every 4–8 seconds; VO at roughly 2.5–3.5 words per second. A beat is a change, not an action.
- **The first 3–5 seconds:** open on a question, a contradiction or a vivid image. Do not open on a logo, a slow pan, or “In today’s world…”.
- **The board:** 8–12 panels; each has shot id, beat, duration, framing/lens, action, camera move, audio/VO, text, route and acceptance. One camera move and one action per shot; describe action in countable beats.
- **No generated text.** Image models garble lettering; keep titles, captions and legal text in code.
- **The board is the budget.** Count external-credit shots, 3D builds and title cards. Scope creep shows up here first.

A 60-second film is about 1,440 frames at 24 fps; 90 seconds is about 2,160. Every frame is a decision you cannot make by accident.

### 4.2 Characters, look-dev and consent (S4–S5)

**Consistency is a production system, not a prompt. A cameo is a consent process, not a button.**

Build one canonical character bible and one reference pack:

- **Identity:** name, role, age band, pronouns, species; want, fear, arc.
- **Look:** build, face, skin, eyes, hair, marks; three hex palette values.
- **Wardrobe A/B:** pieces, materials, wear; signature props.
- **Motion and voice:** posture, walk, gestures, accent, pace; TTS ID or actor.
- **References:** front, three-quarter, side, back; expressions; hands; prop; palette; neutral light; no text.
- **Lock:** seed, model/version, approved hashes, prompt ref, 3D asset path.
- **Never change:** face shape, hair, eye colour, silhouette, palette.
- **Rights:** is this a real person? Release file, scope, expiry, voice licence, disclosure.

**The five-shot test:** generate the same character in five poses/angles; compare face, hair, skin, costume, silhouette and palette. If it fails, fix the **bible or references**, not the prompt. A reusable 3D asset beats any seed; a seed is not a guarantee.

**Look-dev.** Plan the space before modelling every object: floor plan or overhead sketch → blocked geometry → camera → light. Keep a backup before a major rebuild. Use previews as decisions, not finished frames.

| Pass | Setting (community guidance) | Purpose |
|---|---|---|
| Animatic | 720p, 32 samples, temp VO, draft materials | Timing, coverage, camera path, no clipping |
| Look | 2–3 stills, 1080p, 64–128 samples, AgX | Lighting, materials, continuity, identity |
| Final | 1080p/4K, 128–256 samples, denoised | Only approved shots; no sequence re-render for a colour tweak |

The 32-sample/720p and still-count figures are community guidance, not an OpenAI rule. The official Solace case study—an **Astra-era** project, not a 6.3 benchmark—shows the same preview-first discipline: Blender via `bpy`, floor plan first, backup, headless previews, a 30-second/900-frame Cycles tour. Its concept plan still needed professional review; geometry checks were not construction certification.

**Cameo / likeness decision tree.** There is no Astra Cameo. The default is a synthetic cast.

- **Fictional cast (default):** build from references or a 3D asset; no real-person likeness.
- **Stylised avatar of a consenting person:** clearly non-photoreal 3D/2D avatar; release signed; consenter reviews.
- **Photoreal likeness:** real footage or an external reference-based video model, with a written release and the consenter’s approval. Not something Astra’s code route can produce.
- **Public figure, celebrity, minor:** no public-figure impersonation; minors only with guardian consent and extra care. When in doubt, don’t.

**The release is the feature.** Written consent for purpose, media, territory, term, editing, AI processing and publication; the consenter reviews the final likeness; voice is a separate release; no false endorsement, no intimate imagery, no deception; AI disclosure on screen and in the description; an alternate cut without the cameo; secure storage and deletion at project end. This is production policy, not legal advice.

### 4.3 Shoot and sound (S6–S7)

**Choose the engine.**

| Engine | Use it when | Cost / risk |
|---|---|---|
| **Code** (Blender/Cycles, Three.js, 2D/motion) | The shot is a place or object that must stay consistent across angles; a camera move, diagram, title, data story or stylised world. | Compute and iteration tokens; modelling time; “CG plastic” surfaces. No per-clip credit. |
| **External** (image/video via MCP) | Photoreal b-roll, people, crowds, organic motion, one-off vistas or textures. | Credits per image/clip/second; lower control; identity drift; vendor terms and availability. Third-party, not OpenAI-verified. |
| **Hybrid** | Generated still/plate animated in code; a generated actor in a code-built set; real footage with code VFX. | Two toolchains; continuity work; often the best-looking, most controllable route. |
| **Real footage** | The actual person, product or event must be shown truthfully. | Shoot/release time; travel; music/voice rights. The most credible option for testimony. |

**External prompt discipline:** one camera move and one action per shot; countable beats; style up front (format, lens, palette, light, references); anchor with an image where supported; quote first; cap retries at three; 2–4 short takes; log vendor, model, version, prompt hash, seed, licence and cost. Say “external,” not “from Astra.”

**Audio: Astra hears; it does not speak.**

- **Voice:** record a human or use a licensed TTS/voice vendor. No real-voice cloning or soundalike impersonation. Open-source Flite/Piper are workable for scratch.
- **Music:** cleared library or code-driven synthesis (e.g. FluidSynth with a licensed soundfont). One bed; stems; avoid soundalike cues.
- **SFX / ambience:** licensed library, recorded room tone, or simple code synthesis.
- **Chain:** script for the ear → lock VO → cue sheet → mix (voice leads; −14 LUFS integrated, −1 dBTP for web; −23 LUFS for broadcast; verify platform) → captions drafted and corrected → review with Astra.
- **Limits:** 6.3 accepts audio directly and analyses speech, music, background, tone, overlapping speakers and sync. In the API, 20 minutes and 100 MiB per recording, 64 MiB decoded per request, about 1,200 input tokens per minute. It is a fast second pair of ears, not the final authority.

### 4.4 Cameo, effects and the cut (S8–S9)

**The cameo pass.** No Cameo button. If the film has a real-person likeness, it has a pass after sound and before picture lock—with four receipts: (1) signed release, (2) approved reference pack or 3D avatar and a separate voice release, (3) real footage, external reference-based video or a clearly non-photoreal avatar, (4) consenter review, disclosure, alternate cut and withdrawal plan where feasible. No release, no cameo.

**Effects: deterministic first.** Titles, lower thirds, captions, transitions, speed ramps, colour, compositing and VFX overlays are code: FFmpeg, Remotion, GLSL, Three.js or Blender’s compositor. They are repeatable, versionable, cheap and exact. Generative effects are for organic elements—smoke, fire, magic, morphs—not text or legal disclosures. Keep all text in code; one idea per effect; track and match; use licensed assets.

**The cut is an argument.** It decides what to keep, what to lose, and what the audience feels in the gap between shots. Astra can find moments and assemble; you decide the argument.

1. **Rough cut:** story first; temp audio; no polish. Get the order and length right.
2. **Fine cut:** J/L cuts, cut on action, motivated transitions; open on the hook; land the ending.
3. **Picture lock:** no more shot changes; only sound, colour, titles, captions.
4. **Versions:** 16:9 master + 9:16 cutdown + optional 1:1; reframe deliberately, not by crop.
5. **Archive:** EDL/OTIO, project, fonts, LUTs, captions, stems, source; never overwrite an approved cut.

### 4.5 QC, delivery and the do-not-ship list (S10)

**Two-layer QC.** Deterministic checks (`ffprobe` specs, black/frozen frames, loudness, caption timing, safe areas, playability) plus a targeted `video_read` review with timestamps and one fix per issue.

**Reviewer limits.** In ChatGPT, video understanding is a **Work/Codex** surface: MP4/WebM up to 512 MB; not in Temporary Chat or Lockdown; no EKM-encrypted files; the model may inspect only parts; timestamps and transcripts may err. In the API, `video_read` may return frames only, audio only, or partial coverage; audio is capped at 20 minutes/100 MiB per recording and 64 MiB decoded per request. If the result or its output is missing, treat coverage as unknown. A review is not a certificate.

**Delivery spec (starting point).** 1920×1080, 24 or 30 fps (match sources), H.264 MP4; 16:9 master + 1080×1920 9:16 cutdown; AAC stereo 48 kHz; online −14 LUFS integrated/−1 dBTP; broadcast −23 LUFS; SRT/VTT sidecar; title-safe and caption-safe text; package with final, stills, thumbnail, README, rights/consent log, cost ledger, source/project, prompts, EDL and hashes.

**The 10-point do-not-ship:** no story; board and film disagree; visible artifacts; audio clips or buries the voice; captions missing/wrong/late; no release for a real face or voice; no AI disclosure; unlicensed music/footage/characters; wrong or unplayable file; no receipts.

> Would I put my name on it? Would the person in it recognize the truth? If either answer is no, the film is not done.

---

## 5. The efficiency playbook

Astra can spend three currencies at once: **tokens**, **compute** and **credits**. Treat them as separate budgets—and never pay to render the same idea twice.

### 5.1 Three meters

- **Tokens:** $8/1M input, $40/1M output, $0.40 cached input. Cache writes $10/M (30 min) or $20/M (12 h). Above 272k input, the whole request reprices to $16/$60 (cached $0.80). Batch is 50%; Fast is 2×; Ultrafast is not supported on 6.3. Example: 80k cached + 20k fresh input + 20k output ≈ **$0.99** before cache-write; fully uncached ≈ $1.60.
- **Compute:** Blender/Cycles and FFmpeg burn CPU/GPU time, electricity or cloud minutes. A 30-second 1080p Cycles tour can be 900 frames and run for hours; render only the shots and ranges that changed.
- **Credits:** external image, video and voice models bill per image, clip, second or character. Quote before generating; generate exact durations; cap retries. Vendor example, Nov 2026 (a GPT-6 test, not a 6.3 benchmark): one 8-second 720p Seedance 2.0 clip was quoted at ≈15.17 credits, while a 10-second render cost 0.17. On an AI-clip-led film, credits dominate—not tokens.

**Use the right brain.** Astra for the hardest end-to-end work (code, 3D, visual design, audio/video review, persistent builds); Sol for everyday coding/writing/planning; Terra for fast visual understanding/documents/computer use; Luna for high-volume extraction/classification; external models for pixels Astra cannot make; NLE/DAW for frame-accurate trim, colour and final mix.

3× included usage is Plus/Pro/Business Standard and Premium at Standard speed, versus 6.2; it does not apply to Enterprise/Edu/API. Credit rates are unchanged.

### 5.2 The 12 efficiency rules

1. **Gate before generate.** No expensive pixels until story, board and look are approved.
2. **Preview cheap; final once.** Animatic at 720p/32; stills at 64–128; final at 128–256. Render only what changed.
3. **Reuse the world.** One scene, many cameras; one character, many shots; one LUT and title system.
4. **Change one variable at a time.** If camera, light, wardrobe and prompt all change, you learn nothing.
5. **Keep the API request under 272k.** Stage contexts; summarize; do not carry the whole film in one conversation. Codex defaults to 272k (configurable to 872k); the API is 1.05M.
6. **Cache the stable; batch the boring.** Put the bible, style, schema and tools first; the changing shot last. Batch non-urgent text at half price. Fast only when the deadline pays for it.
7. **Route by job.** Astra for hard work and A/V review; lighter models for drafts; external models for pixels; NLE for the final 10%.
8. **Quote external work first.** Cap retries at 3; generate exact durations; do not ask a 15-second model for a 20-second hero.
9. **Persistent mode needs a finish line.** Use it for one long iterate-and-verify job with clear acceptance criteria and a budget. It can use substantially more tokens; the API beta is up to 24h, Codex ∞ is off by default.
10. **Parallelize only separable work.** Codex Ultra uses subagents; ChatGPT’s top level is called Pro. Give each a context pack and disjoint writes. Do not combine persistent reasoning and multi-agent in one API request.
11. **Target the review.** Send the segment you need, not the whole hour; confirm what was read; avoid repeated full-video reads.
12. **Log cost per usable second.** Review spend at each gate. If a shot fails three times, change route, not prompt.

**Guardrails that hold.** Film cap; stage cap; per-shot cap; retries ≤3; quote-first; 20% contingency; a written stop rule (“three failures or cost per finished second over X → change route”); log model, prompt hash, seed, credits and timestamp for every generation.

**Cost per usable second** = (tokens + compute + credits + human hours) ÷ finished seconds. Report it in the README and the defense.

> The cheapest frame is the one you don’t render. The second cheapest is the one you reuse.

---

## 6. The 8-week curriculum

**Format:** 8 weeks × 90-minute studio + 90-minute lab. About 6–7 hours/week (≈48 hours). 12–20 students, one TA. Recorded; written lab cards.

**Audience:** creators, editors, marketers and educators in agencies, in-house teams, schools and nonprofits. No AI experience needed; editing literacy helps. A 60–90s idea by Week 2. Prerequisites: ChatGPT Plus/Pro/Business or Codex, or API access with a hard budget; a 16 GB RAM computer; basic Python/JavaScript for Track B; a render surface (lab station, lab image, cloud desktop or render buddy).

**Two tracks.**

- **Track A — No-code Operator:** directs Astra in plain language with templates and hosted tools; renders via a lab/cloud station or render buddy; edits in DaVinci Resolve or CapCut. Still produces one template-driven code-rendered shot.
- **Track B — Code-enabled Producer:** edits generated code; runs Blender headless and FFmpeg locally/cloud; uses API scripts, optional MCP, version control, render logs and cost telemetry.

Both tracks share the modules, rubric and capstone length.

**Learning outcomes.** Students can: (1) explain what 6.3 Astra does and doesn’t do and route shots to code, external, hybrid or real footage; (2) run greenlight → cut with documentation at each gate; (3) direct Astra efficiently and report cost per usable second; (4) produce and review code-rendered shots with Blender, Three.js and FFmpeg; (5) govern external models, licences and fallbacks; (6) apply consent, disclosure and accessibility standards; (7) deliver a film, a package and a 5-minute defense.

### 6.1 Curriculum at a glance

| Wk | Module | Lab / studio | Deliverable & gate |
|---|---|---|---|
| 1 | **Capability audit & routing** | Ask for a film; get a plan; test a 3-second coded title card; review sample video/audio; route three shots. | Audit/routing memo, budget, 10–15s coded clip. |
| 2 | **Story mode & storyboard** | One-line brief → 3 treatments → beats → 8–12 panels → routed shot list; animate one panel for 8s. | Greenlight, board, shot list v1; Gate A. |
| 3 | **Characters, look-dev & consent** | Character bible, 6–8 references, 3 look-dev stills, 5–10s animatic; likeness decision tree. | Bible, refs, stills, animatic, consent log; Gate B. |
| 4 | **Code-rendered shots** | 15–20s of Blender/Three.js/FFmpeg shots: 720p preview, 1080p final for one; render log; patch and re-render. | Shots, source, preview/final, render log, postmortem. |
| 5 | **External generative & hybrid** | 2–4 external/hybrid shots (5–8s); vendor/cost/licence log; continuity check; hybrid comp. | Sequence, routing rationale, cost/licence log, continuity note. |
| 6 | **Audio: voice, music, sound** | VO + music + 3–5 SFX; stems, mix, SRT; Astra audio review; caption correction. | Stems, mix, SRT, rights/voice log, review notes. |
| 7 | **Cameo pass, effects & cut** | Rough cut from M4–M6; cameo pass or synthetic cast; 3 effects; captions/disclosure; peer review. | 60–90s rough cut v1, SRT, disclosure, peer notes; v2 due W8. |
| 8 | **Persistent production & capstone** | Persistent job with stop condition/budget; final QA; package; peer defense rehearsal. | Film + package + 5-minute defense; package complete before defense. |

### 6.2 Weekly detail

**Week 1 — Capability audit and routing.** Lessons: (1.1) what Astra is/isn’t: text output, tools, 1.05M API context, native A/V review in Work/Codex/API, no video or speech endpoint, `image_generation` is a tool, no Story mode or Cameo, Sora retired; (1.2) the delta and routing: 6.3 vs 6.2 vs 6.0 vs Sora 2; code vs external vs real footage. Demo: ask for a video—Astra declines and offers a plan; code-render a 3-second title card; review supplied video and audio. Lab: test a 30-second idea; audit memo; route three shots; 10–15s coded title/colour card; budget. Deliverable/gate: four capabilities, three limits, three routed shots, two dated sources, a budget, and a clip that plays. Instructor: the refusal is the lesson—don’t rescue it; no Sora hunting; show real latency and spend.

**Week 2 — Story mode and storyboard.** Lessons: (2.1) greenlight: audience, platform, runtime, pitch, must-hit beats, red lines, route, budget; (2.2) board and shot list: 8–12 panels; camera, action, duration, audio, route, acceptance; one camera move and one action per shot; no generated text. Demo: one-line brief → three treatments → beat sheet → eight-panel board → routed shot list. Lab: greenlight one-pager; 8–12 panels; shot list; animate one panel for 8s. Deliverable/gate: every panel names camera, action and duration; ≤12 panels; a clear turn; every shot routed and costed. Instructor: story before polish; ban copyrighted characters; timebox; repair one weak board live.

**Week 3 — Characters, look-dev and consent.** Lessons: (3.1) character bible and reference pack; 6–8 references; look-dev and 720p/32-sample animatic; lock the look before final renders; (3.2) consent-first likeness: no native Cameo; synthetic cast by default; a released real person only with scope, approval, disclosure and alternate cut; voice is separate. Demo: one reference becomes a character sheet; show identity drift, then fix it with the bible and references across two look-dev passes; walk the likeness decision tree. Lab: character bible; 6–8 references; three look-dev stills; 5–10s animatic; consent/licence log. Deliverable/gate: character recognisable across all three stills; any real likeness has a signed scope. Instructor: default to synthetic characters; no public figures or copyrighted characters; have a sample release; budget image generations and back up refs.

**Week 4 — Code-rendered shots.** Lessons: (4.1) Astra as technical director: Blender `bpy`, Three.js, FFmpeg; plan → code → render → inspect → revise; best fits: titles, motion graphics, data/diagrams, procedural or stylised 3D, text-heavy brand sequences; (4.2) render pipeline and review loop: 720p/32-sample animatic → look stills → 1080p final; Cycles vs real-time; H.264/AAC; naming; send renders to Astra with `video_read` for timestamped fixes; re-render only what changed. Demo: a headless preview renders; Astra reviews it, names a timing and a lighting problem; the code is patched and only those frames re-render. Lab: 15–20s of code-rendered shot(s); 720p preview for all; 1080p final for one; source, render log, five-line postmortem. Deliverable/gate: matches board; plays cleanly; reproducible from the log. Instructor: render time is the bottleneck—prebuild the lab scene, test it, schedule background renders, keep fallbacks; no mid-class installs.

**Week 5 — External generative shots and hybrid pipelines.** Lessons: (5.1) which shots need a pixel model: contemporary video generators (e.g. Veo 3.1, Seedance 2.0/2.5, Kling 4.0, Wan 3.0 Prime, MiniMax H3—verify) generate footage directly and suit photoreal/live-action-style shots; access via MCP servers (Shotstack, Picsart), consumer web tools or cleared stock; (5.2) prompt, reference and hybrid discipline: board + character refs; vendor-specific prompts; 2–4 short takes; judge identity/motion/artifacts; expect 5–8s clips and stitch; composite code-rendered elements with generated footage; cameo feasibility via consented external avatar tools or a stylised character. Demo: route three shots with a decision matrix; generate one external shot or play a fallback; Astra reviews it with `video_read`; show a hybrid comp and its provenance. Lab: 2–4 external/hybrid shots (5–8s); log vendor, model, date, prompt, seed, cost, licence; continuity check; one hybrid comp. Deliverable/gate: each shot states what is generated versus code; at least one hybrid; all terms checked. Instructor: re-verify vendors 48 hours out; keep fallback clips; never require four subscriptions; use one pooled account; no photoreal real people without release; label “not from Astra.”

**Week 6 — Audio: voice, music, sound, listening.** Lessons: (6.1) voice: write for the ear; TTS (licensed vendor or local open-source, as in community builds using Flite/Piper) or record a human; pace, pronunciation, performance; no cloning real voices; log voice consent and AI-voice disclosure; (6.2) music, sound and the listening pass: cleared beds or local synthesis (e.g. FluidSynth), stems, room tone, transitions and emphasis; mix so voice leads; platform loudness; send audio directly to Astra—only 6.3 supports audio understanding in the Responses API—for timestamped clarity, timing and pronunciation notes; draft captions, correct by ear. Demo: 20-second VO cut to music and three SFX, mixed and sent to Astra for a timestamped review; captions generated, corrected and compared. Lab: audio for 30–40s; VO, music, 3–5 SFX, stems, mix, SRT draft, licences and voice log. Deliverable/gate: VO intelligible, music under voice, no clipping, captions corrected, every asset licensed. Instructor: no cloning or impersonation; check every music licence; local TTS is the fallback; TTS mangles names—listen; have cleared music ready; protect ears and schedule review breaks.

**Week 7 — Cameo pass, effects and the cut.** Lessons: (7.1) the cameo/likeness pass: integrate the consented character—synthetic, illustrated, 3D proxy or released real person—into shots; check consistency; apply the “would a reasonable viewer be misled?” test; put AI disclosure on screen and in metadata/platform labels; keep the release with the cut; (7.2) effects and captions: cut on action, J/L cuts, motivated transitions; code-rendered titles and overlays; compositing, tracking, colour match; accurate, synced, readable captions; burned-in vs SRT; 16:9, 9:16, 1:1; (7.3) the cut: rough → fine, 60–90s discipline, test screening, peer review, a timestamped `video_read` review, picture lock, delivery. Demo: rough cut assembled; cameo composite shown with its release; captions corrected; Astra watches the cut and returns a timestamped fix list. Lab: cut v1 from Modules 4–6 assets; cameo pass or synthetic cast; three effects; captions and disclosure; peer review; start a fix list. Deliverable/gate: 60–90s rough cut v1, SRT, disclosure, peer notes; v2 due W8. Instructor: enforce the deepfake test and caption accuracy; use the rubric in peer review; do not let effects or external clips overwhelm the story; test-screen on a phone and a monitor.

**Week 8 — Persistent production and capstone.** Lessons: (8.1) persistent production: Codex ∞ (off by default; can spend substantially more), Responses API persistent reasoning (beta, up to 24h, background, hosted `clock`, omit reasoning effort, not with multi-agent), and Codex Ultra subagents; when a long run is worth it; checkpoints, stop conditions and budgets; asset registry and versioning; (8.2) capstone studio and defense: finish the cut, assemble the package, run a final `video_read` review, and rehearse a 3-minute presentation + 2-minute Q&A on choices, failure, fix and cost. Demo: launch a background persistent job with a written stop condition and budget; inspect its log; dry-run a defense. Lab: capstone studio; fix list; final QA; package assembly; peer defense rehearsal; submission. Deliverable/gate: 60–90s film + production package + 5-minute defense; package complete before defense. Instructor: persistent mode spends fast—approve each job, require the cost log, verify the final file on a clean machine, collect releases for the showcase, and grade the defense against evidence, not adjectives.

**4-week intensive.** 4 × 2 × 3-hour sessions (24 contact hours) + 8–10 hours/week. W1 M1–2; W2 M3–4; W3 M5–6; W4 M7–8 and defenses. Capstone 45–60s, 3–5 shots, one external vendor maximum, 3-minute defense, same rubric. Prebuild templates, TTS, cleared assets and confirmed lab/cloud access; two TAs recommended.

---

## 7. Capstone and assessment

**The final is a 60–90s film for a real audience—plus the evidence that you can do it again.**

### Capstone options

- **World Without People (code-led):** 60–90s camera tour of an imagined place—a city, a ship, a house, a landscape—with VO, music, SFX and captions. No human likeness. Best for 3D/world-building; Blender/Cycles or Three.js; image-generated textures; proof of a “re-shootable world.”
- **Object Story (hybrid):** 45–60s product or architecture film: one 3D object, generated textures or plates, titles, VO, one deep-dive detail. Best for product/architecture; code + image generation; brand-safe typography.
- **The Recut (editing):** 60–90s recut of supplied interview/b-roll: find the story, cut it, add motion graphics, captions and a mix. No generated footage required. Best for editors/journalists; Astra as analyst and rough-cut assistant; code-rendered titles/data; rights-cleared footage.
- **Consented Cameo (consent-led):** 45–60s short starring a consenting person as a stylised 3D avatar or an external reference-based shot; release, consenter review, disclosure and an alternate cut. Best for the likeness module; clearly non-photoreal avatar or released external clip; no public figures, no voice cloning.

**Required in every film:** at least one code-rendered shot (Blender/Three.js/FFmpeg title or data sequence counts); at least one hybrid shot (generated still/plate with a code or live-action element, a code element in a generated shot, or code VFX/titles over live action); VO or on-screen text, music, SFX, captions and AI disclosure; a signed release for any real face or voice, otherwise a synthetic cast; a 1080p master, a 9:16 cutdown, and the production package.

**The package:** 1080p MP4, SRT, storyboard, shot list with status, character bible, scripts and prompts, source/project files, render settings, consent/licence log, disclosure text, cost ledger, three stills, README. A stranger should be able to rebuild the film and see what was generated, code-rendered or real.

**Assessment.** Weekly gates: eight pass/fail deliverables; one resubmission; pass all, or one instructor waiver. Peer review: M5 shot set, M7 rough cut, M8 screening. Capstone: 100 points; pass ≥70 with no “Not yet”; Distinction ≥85 with all rows at Proficient or better. Course pass: gates plus capstone ≥70. Defense: 3 minutes + 2 minutes Q&A; evidence, not adjectives.

### 100-point rubric

Levels: Excellent = 100% of the criterion; Proficient = 85%; Developing = 70%; Not yet = ≤50% and fails the row. Pass = ≥70 with no Not yet; Distinction = ≥85 with all rows at Proficient or better.

| Criterion (points) | Excellent | Proficient | Developing | Not yet |
|---|---|---|---|---|
| **Story & structure (15)** | Premise lands in the first 5 seconds; clear turn; satisfying end; every shot earns its place. | Clear story; one soft beat or ending. | Premise or turn unclear; scenes drift. | No story; board and film unrelated. |
| **Craft & visual execution (20)** | Intentional composition, light, motion and consistency; no artifacts; legible titles; clean 1080p. | Mostly polished; minor continuity or artifact issues. | Visible drift, artifacts or legibility problems; uneven pacing. | Broken frames, unreadable titles or unplayable file. |
| **Audio & accessibility (15)** | Clear, well-paced VO; supporting music/SFX; clean mix; accurate, synced, readable captions. | Solid mix; small level, sync or caption slips. | VO buried, abrupt cuts, incomplete or unsynced captions. | Broken audio or no usable captions. |
| **Pipeline, routing & reproducibility (15)** | Every shot routed for a reason; code, external and hybrid separated; source, settings and build reproducible; board-to-film traceable. | Clear routing; minor gaps in logs or sources. | Routing unexplained or assets not reproducible. | Can’t tell what made what; source missing. |
| **Rights, consent, disclosure & honesty (15)** | All assets licensed; signed releases for likeness and voice; consistent AI disclosure; accurate claims about Astra and tools; no impersonation. | Minor documentation gaps; disclosure present and accurate. | Missing licence or consent detail, or vague disclosure. | Unlicensed asset, no consent, deceptive disclosure or a false native-generation claim. |
| **Package & cost discipline (10)** | Complete package; cost ledger within cap; README lets a stranger rebuild; cost per usable second reported. | Complete enough; minor cost or README gaps. | Missing package elements; cost unclear. | Package unusable or missing; budget ignored. |
| **Process defense (10)** | Explains choices, failures, fixes and cost with evidence; answers questions; clear what Astra versus tools did. | Explains the process; some evidence gaps. | Recounts steps but can’t defend choices. | Can’t explain the film or their own role. |

### Quality bar

- **Story:** premise in the first 5 seconds, a turn, an ending; 60–90 seconds.
- **Picture:** no broken frames or artifacts; consistent character, wardrobe and world; intentional light; legible titles.
- **Motion:** motivated cuts; deliberate pacing; no dead air; board-to-film traceable.
- **Sound:** intelligible VO; music under voice; motivated SFX; no clipping; sync; suitable loudness.
- **Text:** accurate, synced, readable captions; AI disclosure on screen and in the description.
- **Rights:** every asset licensed; releases for real likeness or voice; no copyrighted characters; no impersonation.
- **Pipeline:** routing rationale; source archived; render settings and cost ledger; accurate claims about Astra.
- **Delivery:** 1080p MP4 (H.264/AAC), SRT, thumbnail, README, backup.

**Common failure modes:** “Astra made my video” · whole film from one prompt · hunting for Story mode/Cameo/Sora · photoreal humans from code · character drift · context/cost shock · final render before preview · audio as afterthought · rights debt · vendor dependency · scope creep through tools.

---

## 8. Prompt library

Keep the stable prefix (system/developer instructions, bible, style, schema, tools) first; put the per-shot request last. That is what prompt caching can reuse. Keep the stage under 272k input tokens; summarize instead of carrying the whole film.

### T1 — Greenlight and routing

```text
Producer hat. Brief: [one paragraph].
Audience: [who]. Platform: [where]. Runtime: [seconds].
Budget: [cap]. Constraints: [red lines].
Return: logline; three concept options; must-hit beats;
red lines; consent flags; and a per-scene route
(code / external MCP image-video / real footage / hybrid)
with rationale and a cost driver. Flag any shot that
needs a photoreal human or a real person's likeness.
Generate nothing yet.
```

### T2 — Board and shot list

```text
Convert the approved beat sheet into beats.json, then
shots.json conforming to shot-list.schema.json. Give
every shot framing, movement, lens, characters,
continuity, audio, route and an acceptance test. Total
runtime [seconds] ±5%. Every beat maps to at least one
shot. Then write one panel prompt per shot: 16:9,
style refs/[style].png, subject + action + setting +
camera, no legible text or logos. List shots you judge
hard to produce and a cheaper route for each.
```

### T3 — Character lock

```text
Build the reference pack for [NAME] from
character-bible.md: full-body front, three-quarter,
side and back on flat grey in neutral light; expression
sheet (neutral, joy, anger, fear); hands, signature
prop, wardrobe detail. Keep proportions, costume and
palette identical in every panel; leave label space.
State seed, model/version and deviations. This pack is
the single reference authority; add nothing that
contradicts the bible.
```

### T4 — Animatic and look-dev

```text
Using Blender headless (Cycles + AgX) via bpy, build
[scene] from [spec]; keep generated assets and .blend
backups in [path]. Pass 1: every shot at 720p / 32
samples with temp VO and draft materials; render the
animatic only. Pass 2: 2–3 stills per shot (1080p,
64–128 samples) for lighting, material and continuity;
do not re-render the sequence. Report and stop. Pass 3
only after approval: [final spec]. Check camera clipping
and geometry; log samples, render time and paths. No
frame interpolation.
```

### T5 — External shot through MCP

```text
Use [MCP server] and model [vendor/model] to generate
shot [id]: [action]; camera [framing/move]; [duration]s,
[aspect], [fps]. References: [approved refs, within
vendor limit]. Match the character sheet, style frame,
costume and palette. Exclude [artifacts]. Quote first;
cap [N] credits per attempt and three attempts. Return
clip, quote, seed, model version and a one-line variance
note. If the quote exceeds the cap, stop and report.
```

### T6 — Cut and `video_read` QC

```text
Assemble the cut per shots.json and cue_sheet.md;
deterministic titles, captions and transitions only;
target [loudness]; export [spec]. Then review the export
with video_read: (a) does each shot's action and camera
match its panel, (b) where does narration desync from
picture, (c) any garbled text, morphing, clipping or
flashing? Give timestamped issues and one fix each.
State which frame and audio ranges were actually read; if
coverage is incomplete, say so.
```

### Bonus — Audio cue sheet

```text
Build a cue sheet for [shots.json]: VO lines, music cues,
SFX and ambience with timecodes; source and licence for
each; loudness target; stems to deliver. Then review
[rough_mix.wav] for intelligibility, pronunciation,
sync drift and music masking the voice. Return
timestamped fixes and a caption draft. Do not generate
speech or clone a voice.
```

### Bonus — Likeness pass

```text
Plan a likeness pass for [person]: confirm the signed
release scope; build or lock the reference pack / 3D
avatar; list the shots; write identity-locked prompts;
check no public-figure or voice-clone use; prescribe
disclosure text and an alternate cut without the cameo.
Generate nothing until the release is on file and the
consenter has approved the references.
```

---

## 9. Working documents

### Minimum shot list

```json
{
  "project": "Night Market",
  "version": "0.3",
  "format": {"width": 1920, "height": 1080, "fps": 24},
  "shots": [{
    "shot_id": "S03_01",
    "scene": "The empty stall",
    "beat": "the empty stall",
    "order": 3,
    "duration_sec": 4,
    "action": "camera drifts past a closed stall; one lamp flickers twice, then dies",
    "camera": {"framing": "wide", "movement": "slow dolly left", "lens_mm": 28, "height_m": 1.6},
    "characters": [],
    "continuity": {"wardrobe": "n/a", "props": ["lamp", "stall"], "lighting": "cold blue, one warm practical"},
    "audio": {"vo": "Every night, the same light.", "music_cue": "low drone", "sfx": ["lamp buzz", "traffic"]},
    "route": "code_3d",
    "tool": "Blender/Cycles",
    "references": ["refs/street/style_v2.png"],
    "seed": null,
    "asset_version": "street_v03",
    "status": "animatic",
    "retries": 0,
    "cost": {"credits": 0, "usd": 0},
    "acceptance": ["lamp flicker reads", "no camera clipping", "matches panel 3", "4.0s ±0.2"]
  }]
}
```

The full JSON Schema (route enums, prompt refs, statuses, cost fields) lives in `research/workflow.md`. The point is not the schema; it is that every shot has an owner, a route, a reference, a cost and a test.

### Character bible template

```text
# Character Bible — [NAME] (role, vNN)
Story: want / fear / arc. Pronouns, age band, species.
Look: build, face, skin, eyes, hair, marks; three hex palette.
Wardrobe A/B: pieces, materials, wear; signature props.
Motion & voice: posture, walk, gestures, accent, pace; TTS ID or actor.
References: refs/[NAME]/{front,side,3q,back,expr_*,wardrobe_*,prop_*}.png, palette.png.
Lock: seed(s), model + version, approved hashes, prompt_ref, 3D asset path.
Never change: face shape, hair, eye colour, silhouette, palette.
Risks: profile drift, hair length, logos, lighting shifts.
Rights: real person? release file, scope, expiry, voice licence, disclosure text.
```

### Cameo release checklist

- [ ] Signed release: purpose, media, territory, term, editing, AI processing, publication.
- [ ] Consenter reviews the final likeness; approval recorded.
- [ ] Voice is a separate release; no cloning or soundalike.
- [ ] AI disclosure on screen and in description/platform labels.
- [ ] Alternate cut without the cameo; withdrawal plan if feasible.
- [ ] Reference images and release stored securely; deleted at project end.

**No release, no cameo.** If the release is not in the folder, the likeness is not cleared. A verbal “it’s fine” is not a release; a public figure’s openness is not consent; a minor needs a guardian. When in doubt, recast synthetic.

### Folder and versioning tree

```text
film-[slug]/
  00_greenlight/  brief.md, greenlight.md, budget.csv
  01_story/       beats.json, script_v1.md, vo_timing.csv
  02_storyboard/  shots.json, panels/, contact_sheet.png
  03_characters/  character_bible.md, refs/, 3d/
  04_lookdev/     animatic_v1.mp4, stills/, notes.md
  05_shots/       [shot]/v01/, v02/, manifest.csv
  06_audio/       vo/, music/, sfx/, mix/, cue_sheet.md
  07_cameo/       release.pdf, refs/, inserts/
  08_edit/        project.otio, titles/, captions/, cut_v01.mp4
  09_delivery/    master_1080p.mp4, platform/, captions/, qc.md
  _archive/       superseded versions, changelog
```

Increment `vNN`; never overwrite; name cuts `cut_vNN`; store prompt/seed/model refs in the shot manifest; delivery contains only hashed, approved files.

### Budget guardrails

| Guardrail | Setting | Enforced at |
|---|---|---|
| Film cap | Total tokens + compute + credits, approved before production. | S1 |
| Stage cap | Per-stage share; re-approve on overrun. | Each gate |
| Per-shot cap | Credits and retries (max 3). | S6 |
| Approval threshold | Written OK above a set credit/token amount. | Before external calls |
| Quote-first | No generation without a quote. | S5/S6 |
| Contingency | 20% reserve. | S1, S10 |
| Stop rule | Three failed attempts or cost per finished second over X → change route. | S6 |
| Logging | Model, prompt hash, seed, credits, timestamp for every generation. | Every call |

### QA checklist

- [ ] **Story:** hook in the first 5 seconds, every beat present, ending lands, claims sourced.
- [ ] **Picture:** shots match panels; no clipping or morphing; consistent grade; no visible seams.
- [ ] **Characters:** identity and costume match refs; cameo consented and labelled; no unauthorised real people.
- [ ] **Audio:** VO intelligible; music under VO; target loudness; no clipping; sync checked; licences logged.
- [ ] **Text:** titles/captions legible at phone size, inside safe areas, spelling checked, captions accurate and timed.
- [ ] **Technical:** resolution/fps/codec/colour specs; runtime; audio channels; caption sidecars; no black or frozen frames.
- [ ] **Rights:** releases, licences, AI disclosure, platform policy, model terms; no public-figure impersonation; voice consent.
- [ ] **Review evidence:** `video_read` coverage confirmed for every reviewed segment.

**The handover test:** a stranger can open the folder, read the README, rebuild the film, see what was generated, code-rendered or real, and find every release, licence and cost. If they cannot, the package is not finished.

---

## 10. Sources and method

Primary sources are OpenAI docs and Help Center pages. Reporting, vendor posts and community guides are labeled and used for practice, not as product proof. Negative claims (“no Story mode,” “no Cameo,” “no native video generation”) are based on the docs reviewed as of 18 December 2026—not universal proof of absence. No hands-on model tests were run for this handbook.

**Core sources**

- OpenAI Learn, “GPT-6.3 Astra” (11 Dec 2026): <https://learn.chatgpt.com/docs/whats-new/gpt-63-astra>
- OpenAI API, “GPT-6.3 Astra” model page: <https://developers.openai.com/api/docs/models/gpt-6.3-astra>
- OpenAI API, “Video understanding”: <https://developers.openai.com/api/docs/guides/tools-video-understanding>
- OpenAI API, “Audio understanding”: <https://developers.openai.com/api/docs/guides/audio-understanding>
- OpenAI API, “Persistent reasoning”: <https://developers.openai.com/api/docs/guides/persistent-reasoning>
- OpenAI Learn, “Long-running work”: <https://learn.chatgpt.com/docs/long-running-work>
- OpenAI Learn, “Models”: <https://learn.chatgpt.com/docs/models>
- OpenAI Help Center, “Model Release Notes”: <https://help.openai.com/en/articles/9624314-model-release-notes>
- OpenAI Help Center, “Agentic tools in ChatGPT”: <https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt>
- OpenAI Help Center, “What to know about the Sora discontinuation”: <https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation>
- OpenAI, “Sora 2 is here” (30 Sep 2025): <https://openai.com/index/sora-2/>
- Engadget, character cameos (30 Oct 2025): <https://www.engadget.com/ai/openais-character-cameos-will-let-you-put-pets-and-original-personas-in-sora-videos-123043189.html>
- OpenAI Learn, “Architectural visualization with Astra” (undated; Astra-era Solace project, not 6.3-specific): <https://learn.chatgpt.com/blog/architectural-visualization-with-astra>
- Simon Willison, “GPT-6.3 Astra is a beast at video creation and 3D modeling” (13 Dec 2026): <https://simonwillison.net/2026/Dec/13/astra-is-a-beast/>
- 36kr, “GPT-6.3 Astra… LLM is eating video models” (14 Dec 2026): <https://eu.36kr.com/en/p/4111869452637833>
- Huawei Cloud community, “GPT-6.3 Astra video production guide” (16 Dec 2026; community, not official): <https://bbs.huaweicloud.com/blogs/564742>
- Picsart, “GPT-6.3 Astra is now in Picsart MCP” (15 Dec 2026; vendor): <https://picsart.com/blog/gpt-6-3-astra-in-picsart/>
- Shotstack, “Can ChatGPT make videos? What works now that Sora is gone” (Nov 2026; vendor, GPT-6 tests): <https://shotstack.io/learn/can-chatgpt-make-videos/>
- OpenAI API, “MCP” guide: <https://developers.openai.com/api/docs/mcp>
- OpenAI API, “GPT-6.2 Astra” and “GPT-6 Astra” model pages: <https://developers.openai.com/api/docs/models/gpt-6.2-astra> and <https://developers.openai.com/api/docs/models/gpt-6-astra>

**What to re-check before each cohort:** model availability and price; API long-context and cache rates; video/audio limits; ChatGPT vs Codex surfaces; persistent-mode availability; MCP terms and vendor prices; video-model availability and duration caps; platform AI-disclosure and likeness rules. The Solace case study is Astra-era, not a 6.3 benchmark; the reported “53-minute video” was a 53-minute build, not one-shot output.

*Not legal advice. Consent, publicity and synthetic-media rules vary by jurisdiction and platform; have counsel review a commercial release. “GPT,” “ChatGPT,” “Codex” and “Sora” are OpenAI marks; this independent curriculum is not affiliated with or endorsed by OpenAI.*

---

*“Direct the system. Keep the receipts. Ship the film.”*

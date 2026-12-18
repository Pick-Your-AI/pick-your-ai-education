# GPT-6.3 Astra Video Production
### An 8-week practical curriculum for creators, editors, marketers, and educators

*Version 1.0 · 18 December 2026 · companions: `research/BRIEF.md`, `evidence.md`, `workflow.md`*

**Thesis.** GPT-6.3 Astra is a text-output reasoning model that plans, codes, renders via tools (Blender, Three.js, FFmpeg), reviews audio and video, and orchestrates external models. It is not a native text-to-video model, has no Story mode or Cameo, and Sora was discontinued in 2026 (app April, API September). Students build the requested pipeline with Astra—not from a menu of buttons.

**Pipeline map.** M2 story mode → storyboard; M3 characters; M4–M5 full video (code-rendered; external/hybrid); M6 audio; M7 cameo → effects → cut; M8 production. Skills build: audit → story/storyboard → characters/look-dev → code shots → external/hybrid → audio → edit/effects/captions → production. "Story mode" names this framework; Sora 2's Cameo and the Sora app's storyboard/remix/stitching features have no Astra equivalent.

**Audience and prerequisites.** Creators, editors, marketers and educators; no AI experience needed, editing literacy helps. Capstone briefs: creator short, editor's trailer/explainer, marketer's product/social film, educator's lesson intro. Prerequisites: a 60–90s idea by Week 2; ChatGPT Plus/Pro/Business or Codex, or API access with a hard budget; 16 GB RAM; basic Python or JavaScript for Track B; a render surface (lab/cloud station or render buddy). Pre-work: verify tools, collect cleared assets, sign a likeness release.

**Learning outcomes.** Students can: (1) explain what 6.3 Astra does and doesn't do and route shots; (2) run greenlight → cut with documentation; (3) direct Astra efficiently—preview-first, context hygiene, caching, batch, persistent mode, subagents—and report cost per usable second; (4) produce and review code-rendered shots, govern external models and licences, apply consent and accessibility standards, and deliver the film, production package and 5-minute process defense.

## Format, tracks and intensive

- **Format.** 8 weeks × (90-minute live + 90-minute lab), or one 150-minute studio + async lab; 6–7 hours/week, ~48 hours; 12–20 students, one TA; recorded. Each live session includes a 20-minute demo; labs run 90 minutes; the Week 8 demo is 15.
- **Track A — No-code Operator.** Directs Astra in plain language using templates and hosted tools; renders via a lab/cloud station or render buddy; edits in DaVinci Resolve or CapCut. Evidence: prompt/decision logs, project file, routing memo; still makes a template-driven code shot.
- **Track B — Code-enabled Producer.** Edits generated code; runs Blender headless and FFmpeg locally or cloud; uses API scripts, optional MCP, version control, render logs and cost telemetry. Evidence: repository, parameterised scenes, build script, API logs.
- **Shared.** Same modules, rubric and capstone length; A may pair with a B render buddy but directs and assembles their own film.
- **4-week intensive.** 4 × 2 × 3-hour sessions (24 contact hours) + 8–10 hours/week. W1: M1–2; W2: M3–4; W3: M5–6; W4: M7–8 and defenses. Capstone 45–60s, 3–5 shots, one external vendor max, 3-minute defense, same rubric. Prebuilt templates, ready TTS, cleared assets and lab/cloud access mandatory; two TAs recommended.

## Tools and access reality

Verify accounts, prices and terms before each cohort; the Sora shutdown is the cautionary tale.

- **Directing:** ChatGPT Plus/Pro/Business or Codex; or API access to `gpt-6.3-astra` with a hard cap.
- **Render/encode:** Blender current LTS (4.2+) headless, Three.js + Node, FFmpeg, Python; Git for B.
- **Image and audio:** hosted `image_generation`; licensed or local TTS (Flite/Piper); cleared music/SFX; Audacity. Astra has no speech or standalone image endpoint.
- **Editing:** DaVinci Resolve (free) or CapCut; FFmpeg; a caption tool.
- **Optional MCP:** Shotstack, Picsart or others—third-party, not OpenAI-verified, separate accounts/costs/permissions. Treat outputs as untrusted; check data-sharing and write permissions. One capped class-pool account plus manual upload/download fallback; no required vendor.
- **Hardware:** lab image or cloud desktop, 16 GB RAM; GPU optional. "No-code" is not tool-free: everyone needs an execution surface.

## Rights, disclosure and money

- **Likeness and consent.** Written release for any real face, voice or persona: scope, media, term, revocation; guardian consent for minors. No impersonation, intimate imagery, false endorsement or cloned real voices. A "cameo" is a consented, documented character—synthetic, illustrated, 3D-proxied or released—never a button.
- **Disclosure.** Label AI-assisted or synthetic content on screen and in descriptions/platform settings; state what Astra did versus what external models generated; keep a provenance log; never write "Astra generated this video." Check institutional policy.
- **Copyright.** Owned or licensed assets only; no copyrighted characters, music or footage; verify vendor commercial-use terms and log them; credit humans.
- **Cost.** As of 18 Dec 2026: $8/$40 per 1M input/output tokens, $0.40 cached input, $16/$60 over 272k tokens, Batch half, Fast 2×; ChatGPT Plus/Pro/Business get ~3× GPT-6.2 usage; Ultrafast unsupported on 6.3. Persistent/"Ultra" runs and external clips spend more. Suggested caps: $25 API, $25 external, $20 lab/cloud, one capped class MCP pool. Log paid calls, estimate first, report cost per usable second; give unattended jobs deadlines.

## Weekly modules

### Week 1 — Capability audit and routing

**Lessons.** 1.1 What Astra is and isn't: text output, tool calls, 1.05M API context (Codex defaults to 272k), native text/image/audio input, video via `video_read`; no video pixels, no Story mode or Cameo, no speech or standalone image endpoint. 1.2 Model delta: 6.2 took text and images only, without audio/video understanding, `video_read` or persistent mode; GPT-6 added no audio/video understanding; Sora 2 was a diffusion generator, not a predecessor. Then routing: code, external, hybrid or practical.

**Demo.** Ask for a 10-second video: Astra cannot output video and offers a plan or code. Code-render a 3-second title card, review supplied video and audio, and show cost.

**Lab.** Test a 30-second idea: direct video, a storyboard still via `image_generation`, video and audio review; log results. Inventory tools and budget, route three shots, make a 10–15s coded title card. A: lab template; B: API.

**Deliverable (gate).** Audit/routing memo, tool-budget inventory, coded clip. Pass = four capabilities, three limits, three routed shots, two dated sources, a budget, a playing clip.

**Tools.** ChatGPT/Codex or API; Blender + FFmpeg; sample media; cost sheet.

**Why.** Its strengths are planning, code, visual design and review; only 6.3 hears audio and watches video in the Responses API—6.2 could not. Test cheaply before rendering; never prompt for a finished film.

**Instructor notes.** The limitation is the lesson—don't rescue it. No Sora hunting; show real latency and spend; keep a fallback and cleared media.

### Week 2 — Story mode and storyboard

**Lessons.** 2.1 Greenlight: brief → audience → pitch → 60–90s beat sheet; constraints; "story mode" is a method, not a feature. 2.2 Board and shot list: 8–12 panels with camera, action, duration, text, audio intent; use `image_generation` and 3D stills (per OpenAI's case study); label shots code/external/hybrid/practical with costs.

**Demo.** A one-line brief becomes three treatments, a beat sheet, an eight-panel board and a routed shot list.

**Lab.** Greenlight one-pager, 8–12 panels and a shot list; animate one panel for 8s. A: prompts + `image_generation` + template; B: code-drawn panels or Blender stills.

**Deliverable (gate).** Greenlight, board, shot list v1. Pass = every panel names camera, action, duration; ≤12 panels; a clear turn; every shot routed and costed.

**Tools.** ChatGPT/Codex, `image_generation`, board template, Blender stills.

**Why.** OpenAI claims closer storyboard adherence; the board is the contract for code and outside models. 6.3 can review the 8s test—6.2 could not.

**Instructor notes.** Grade clarity, not artwork; ban copyrighted characters; timebox panels; repair one weak board live.

### Week 3 — Characters, look-dev and consent

**Lessons.** 3.1 Character bible and references—identity, silhouette, palette, wardrobe, props, motion rules, negative constraints; 6–8 references from `image_generation`, code turnarounds or a 3D proxy; look-dev at 720p/32 samples, locking look before final renders. 3.2 Consent-first likeness—release, scope, minors, no voice cloning or impersonation, AI disclosure; synthetic cast by default.

**Demo.** One reference becomes a character sheet; show drift and fix it across two look-dev passes. Walk the likeness tree: synthetic cast by default; a released real person only with paperwork.

**Lab.** Bible, 6–8 references, three look-dev stills and a 5–10s animatic; start a consent/licence log. A: prompts + `image_generation` + template; B: code turnarounds, render settings, version control.

**Deliverable (gate).** Bible, references, three stills, animatic, consent log, look-lock note. Pass = character recognisable across stills; any real likeness has signed scope.

**Tools.** `image_generation`, Blender/Three.js, release forms, version control.

**Why.** Astra can watch the animatic with `video_read` and flag drift; 6.2 could only judge stills. Community guidance (Huawei Cloud, Dec 2026): 720p/32-sample animatics, 2–3 stills per pass.

**Instructor notes.** Synthetic characters by default; no public figures or copyrighted characters; have a sample release; back up references.

### Week 4 — Code-rendered shots

**Lessons.** 4.1 Astra as technical director: plan → code → render → inspect → revise with Blender `bpy`, Three.js and FFmpeg; floor plans, geometry checks, backups, headless renders. Best-fit: titles, motion graphics, data, procedural 3D. 4.2 Render pipeline: 32-sample 720p animatic → stills → 1080p final; Cycles or real-time; frame budgets; H.264/AAC; then `video_read` review and re-render only affected shots.

**Demo.** A headless preview renders; Astra names a timing and lighting problem; the code is patched and only those frames re-render. Show render time and cost.

**Lab.** 15–20s of code-rendered shot(s): 720p preview, 1080p final for at least one, source, render log, five-line postmortem. A: template + prompt loop; B: edit and parameterise code, commit. No Blender? Use Three.js or an instructor render.

**Deliverable (gate).** Shots, source, preview and final, render log (settings, samples, minutes, cost), postmortem. Pass = matches board, plays cleanly, reproducible.

**Tools.** Blender headless, Three.js, FFmpeg, Python, API, Git.

**Why.** Official case study (version unstated): Blender scenes via `bpy`, previews, inspection, a 30s 1080p/900-frame Cycles tour. 36kr: "a world you can revisit, not a one-off video"; 6.2 lacked native video review.

**Instructor notes.** Render time is the bottleneck: pre-build the scene, test lab hardware, schedule background renders, keep fallbacks.

### Week 5 — External generative shots and hybrid pipelines

**Lessons.** 5.1 Pixel models: dedicated video generators (Veo 3.1, Seedance 2.0/2.5, Kling 4.0, Wan 3.0 Prime, MiniMax H3—verify availability) output photoreal or live-action footage directly; access via MCP (Shotstack, Picsart), web tools or cleared stock—separate terms and costs. 5.2 Hybrid discipline: references, vendor prompts, 2–4 takes of 5–8s, then stitch; composite code and generated elements; cameo only via consented avatar tools or a stylised character.

**Demo.** Route three shots with a decision matrix; generate one external shot (or play a fallback); Astra reviews it with `video_read`; show a hybrid comp and provenance.

**Lab.** 2–4 external/hybrid shots of 5–8s; log vendor, model, date, prompt, seed, cost, licence; continuity check; one hybrid comp. A: web tools + pool; B: MCP/API with spend telemetry.

**Deliverable (gate).** Three-shot sequence, routing rationale, vendor/cost/licence log, continuity note. Pass = each shot says generated vs code; at least one hybrid; terms checked.

**Tools.** External tools or class-pool MCP; `image_generation`; cleared library; editor.

**Why.** 6.3 reviews external clips with `video_read` and audio—new versus 6.2—but generation is third-party; Sora 2 was a different paradigm and is gone.

**Instructor notes.** Re-verify vendors 48 hours out; keep fallbacks; one pooled account, never four subscriptions; no photoreal real people without release; log dates/versions.

### Week 6 — Audio: voice, music, sound, listening

**Lessons.** 6.1 Voice: write for the ear; TTS (licensed or local, e.g. Flite/Piper) or record a human; pace, pronunciation, performance; no real-voice cloning; log consent and AI-voice disclosure. 6.2 Music and sound: cleared beds or local synthesis (e.g. FluidSynth), stems, room tone, transitions; voice leads the mix; platform loudness; send audio to Astra—only 6.3 supports audio understanding in the Responses API—for timestamped clarity, timing and pronunciation notes; draft captions with an ASR/editor tool, then correct by ear.

**Demo.** A 20s VO mixes with music and three SFX; Astra returns a timestamped review; captions are generated, corrected and compared.

**Lab.** Audio pass for 30–40s: VO, music, 3–5 SFX, stems, mix, SRT draft, licences, voice log. A: consumer TTS + editor; B: local TTS, FFmpeg loudness, API review.

**Deliverable (gate).** Stems, mix, SRT, rights/voice log, review notes. Pass = VO intelligible, music under voice, no clipping, captions corrected, assets licensed.

**Tools.** TTS (Flite/Piper or vendor), cleared music/SFX, editor, FFmpeg.

**Why.** Audio understanding is new in 6.3; 6.2 and GPT-6 could not hear. A second pair of ears, not final authority; no speech endpoint. VO first; one music bed; keep stems separate.

**Instructor notes.** No voice cloning or impersonation; check music licences; TTS mangles names—listen; insist on accurate captions; schedule ear breaks.

### Week 7 — Cameo pass, effects, captions and the cut

**Lessons.** 7.1 Cameo/likeness pass: integrate the consented character (synthetic, illustrated, 3D proxy or released person); test "would a viewer be misled?"; AI disclosure on screen and in metadata; keep the release with the cut—there is no Cameo button. 7.2 Effects and captions: J/L cuts, motivated transitions; code-rendered titles; compositing, tracking, colour match; accurate, synced captions; burned-in or SRT; 16:9, 9:16, 1:1. 7.3 The cut: rough → fine; 60–90s discipline; test screening; peer review; `video_read` notes; picture lock; delivery (1080p H.264/AAC, SRT, archive).

**Demo.** Assemble a rough cut; show a cameo composite with its release; correct captions; Astra returns timestamped fixes via `video_read`.

**Lab.** Cut v1 from M4–6 assets: cameo pass or synthetic cast, three effects, captions, disclosure; peer review; fix list. A: Resolve/CapCut; B: editor or scripted titles/captions/encode with FFmpeg plus archive.

**Deliverable (gate).** 60–90s rough cut v1, SRT, disclosure, peer notes; v2 due start of Week 8. Pass = cut plays, captions match, disclosure present, notes address story and sound.

**Tools.** Resolve/CapCut, FFmpeg, captioning, Astra with `video_read`.

**Why.** Timestamped review of the actual cut is a 6.3 capability; older models couldn't watch the film. Sora's storyboard/remix/stitching features don't exist here—the cut is yours. Batch the fix list; lock picture before final polish.

**Instructor notes.** Enforce the deepfake test and caption accuracy; don't let effects or external clips overwhelm the story; test-screen on a phone; check clearances before export.

### Week 8 — Persistent production and capstone

**Lessons.** 8.1 Persistent production: Codex's ∞ persistent mode (off by default; can spend much more), Responses API persistent reasoning (beta, up to 24h, background, `clock` tool, omit reasoning effort), Codex "Ultra" subagents; checkpoints, stop conditions, budgets, asset registry. 8.2 Capstone studio and defense: finish the cut, assemble the package, run a final `video_read` review, rehearse a 3-minute presentation + 2-minute Q&A on choices, failure, fix and cost.

**Demo.** Launch a background persistent job with a stop condition and budget; inspect its log; dry-run a defense.

**Lab.** Capstone studio: fix list, final QA, package assembly, peer defense rehearsal, submission.

**Deliverable (capstone).** 60–90s film + production package + 5-minute defense. Package: 1080p MP4, SRT, storyboard, shot list, character bible, prompts, source/project files, render settings, consent/licence log, disclosure, cost ledger, three stills, README. Gate = package complete.

**Tools.** Everything above; persistent modes; budget dashboard.

**Why.** Persistent reasoning and multi-day work are new; 6.2 had none. The 1.05M API context holds the package; only 6.3 reviews final audio and video. Persistent runs need a deadline, stop condition and cap.

**Instructor notes.** Persistent mode spends fast—approve jobs and require the cost log; verify the final file on a clean machine; schedule defenses; collect showcase releases; grade evidence, not adjectives.

## Capstone and assessment

**Capstone design.** A 60–90s film for a real audience: board (W2), character and animatic (W3), code shot (W4), external/hybrid (W5), audio (W6), rough cut (W7), final cut and package (W8). Required: ≥1 code-rendered shot; ≥1 hybrid shot combining a generated still or clip (`image_generation` or external) with a code or shot element (a full external clip is encouraged, not mandatory—access and budgets vary); VO, music, SFX, captions, AI disclosure; a signed release for any real person, else a synthetic cast. Deliverables: film, the M8 production package, and the 5-minute process defense.

**Assessment plan.**

- **Weekly gates (pass/fail).** Eight deliverables; pass = meets the week's checklist; one resubmission within a week; all eight passed (one waiver allowed) to defend. Course pass = gates plus capstone ≥70; Distinction ≥85.
- **Peer review.** Two rounds—M5 shot set, M7 rough cut—plus the M8 test screening. Each reviewer gives three things that work, two that confuse and one must-fix; authors include notes in the package.
- **Final capstone (100 points).** Scored with the rubric by the instructor plus one guest or peer-trained reviewer; the 5-minute process defense is criterion 7. Pass = ≥70 and no "Not yet" row.
- **Defense.** 3 minutes + 2 minutes Q&A: what Astra versus other tools did, one failure and its fix, routing, cost per usable second, what you would change. Evidence, not adjectives. AI use is expected; log prompts, code, tools and costs; undisclosed external films fail.

**Capstone rubric (100 points).** Excellent 100% of criterion, Proficient 85%, Developing 70%, Not yet ≤50% (fails the row). Pass = ≥70 with no Not yet; Distinction = ≥85 with all rows Proficient or better.

| Criterion (points) | Excellent | Proficient | Developing | Not yet |
|---|---|---|---|---|
| Story and structure (15) | Premise in 10s; clear turn; satisfying end. | Clear story; one soft beat. | Premise or turn unclear; scenes drift. | No story; board and film unrelated. |
| Craft and visual execution (20) | Composition, light, motion, consistency; no artifacts; legible titles. | Mostly polished; minor continuity or artifact issues. | Visible drift, artifacts, legibility problems or uneven pacing. | Broken frames, unreadable titles or unplayable file. |
| Audio and accessibility (15) | Clear VO; clean mix; accurate, synced, readable captions. | Solid mix; small level, sync or caption slips. | VO buried, abrupt cuts, incomplete or unsynced captions. | Broken audio or no usable captions. |
| Pipeline, routing and reproducibility (15) | Every shot routed; code, external and hybrid separated; reproducible source and settings. | Clear routing; minor gaps in logs or sources. | Routing unexplained; assets not reproducible. | Can't tell what made what; source missing. |
| Rights, consent, disclosure and honesty (15) | Assets licensed; signed likeness/voice releases; consistent AI disclosure; accurate claims; no impersonation. | Minor documentation gaps; disclosure accurate. | Missing licence or consent detail, or vague disclosure. | Unlicensed asset, no consent, deceptive disclosure or false native-generation claim. |
| Package and cost discipline (10) | Complete package; ledger within cap; README lets a stranger rebuild; cost per usable second. | Complete enough; minor cost or README gaps. | Missing package elements; cost unclear. | Package unusable or missing; budget ignored. |
| Process defense (10) | Explains choices, failures, fixes and cost with evidence; clear Astra-versus-tools split. | Explains the process; some evidence gaps. | Recounts steps but can't defend choices. | Can't explain the film or their own role. |

## Quality bar and common failure modes

**Quality bar checklist.** Before any gate and before delivery:

- [ ] **Story:** premise in 10s, a turn, an ending; 60–90s.
- [ ] **Picture:** no broken frames; consistent look; intentional light; legible titles; right aspect ratio.
- [ ] **Motion:** motivated cuts; deliberate pacing; no dead air.
- [ ] **Sound:** intelligible VO; music under voice; motivated SFX; no clipping; sync; loudness.
- [ ] **Captions and disclosure:** accurate, synced, readable; AI disclosed on screen and in descriptions.
- [ ] **Rights:** assets licensed; releases for real likeness and voice; no copyrighted characters or impersonation.
- [ ] **Pipeline:** routing rationale; archived source; render settings; cost ledger; accurate claims.
- [ ] **Delivery:** 1080p MP4 (H.264/AAC), SRT, thumbnail, README, backup.

**Common failure modes.**

- **"Astra made my video."** Add a provenance line: what Astra did versus tools.
- **Whole film from one prompt.** Gate at storyboard; one shot at a time.
- **Chasing Story mode, Cameo or Sora.** No Astra feature; Sora is retired.
- **Photoreal humans or lip-sync from code.** External models with consent, or stylise.
- **Context bloat and cost shock** over 272k. Use proxies, timestamps, metadata, budgets.
- **Final render before preview; unattended persistent runs.** Three-pass render, stop conditions, caps.
- **Audio afterthought.** VO first; human listen; check captions.
- **Rights debt and vendor dependency.** Releases at every gate; one vendor; portable prompts—the Sora lesson.

## Instructor preparation and required setup

- **2–3 weeks before:** build and record the demo film; verify tools, accounts, prices and terms; build and test the lab image (Blender LTS, FFmpeg, Node/Python, editor, sample media); set API and class-pool MCP caps; prepare cleared assets, release/licence templates, budget sheet and fallback clips; purge Sora/Story mode/Cameo references.
- **Weekly:** re-verify vendors and API 48 hours ahead; reset budgets; post lab cards; test projector and audio; run a 10-minute "what changed" segment.
- **Staffing:** one instructor + one TA per 15–20 students; two TAs for the intensive.
- **Setup checklist:** plan/API access; Blender; FFmpeg; editor; TTS; optional MCP; lab/cloud access; release/licence templates; cost tracker; backup. Provide lab/cloud access; don't assume GPUs or paid tools; free tiers may watermark or limit; no-code students still need a render station.
- **Close:** collect showcase permissions; archive exemplars; each student names one thing they would never delegate to Astra.

**Fact base.** Claims follow `research/BRIEF.md` and `evidence.md` (18 December 2026); re-verify before each cohort.

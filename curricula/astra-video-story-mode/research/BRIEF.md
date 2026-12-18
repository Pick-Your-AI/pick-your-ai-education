# Research brief — GPT-6.3 Astra video curriculum

> **Working note, superseded in places.** This was the initial brief. Corrections are in `evidence.md`; the final handbook and `FACT-CHECK.md` take precedence. In particular: the “53-minute video” was a 53-minute build; the Solace case study is Astra-era, not 6.3-specific; 3× usage is limited to Plus/Pro/Business Standard/Premium; Codex defaults to 272k (API 1.05M).

Date: 18 December 2026. Working folder: `astra-video-curriculum/`.

## What the user wants

A curriculum on **GPT-6.3 Astra and video editing, creation, and creative workflows**:

- Where and how Astra excels; how to use it; how to use it efficiently.
- Differences from older models.
- A "story mode" workflow: storyboard → characters → full video → audio → cameo → effects → cut.
- A practical curriculum.

## Verified facts (as of 18 Dec 2026 — primary sources first)

### What GPT-6.3 Astra is

- Released **11 December 2026** in ChatGPT, Codex, and the API; model ID `gpt-6.3-astra`.
- OpenAI: "most capable model yet for coding, visual design, and analysis"; "a better collaborator" (announcement headline reportedly).
- API modalities: **input text, image, audio; output text only**. Video is read through the native `video_read` tool; audio can be sent directly. **Only GPT-6.3 Astra currently supports audio understanding and video understanding in the Responses API.**
- **No `v1/videos` endpoint, no image generation endpoint, no speech generation endpoint, no transcription endpoint.** `image_generation` is available as a hosted tool. The model plans, writes code, and calls tools; it does not emit video pixels itself.
- 1,050,000-token context window; 922,000 max input; 128,000 max output; knowledge cutoff 18 May 2026.
- Standard API pricing: $8 / 1M input, $40 / 1M output; cached input $0.40; long context above 272k changes rates to $16 input / $60 output (entire request); Batch half price; Fast mode 2x.
- ChatGPT/Codex subscription: Plus/Pro/Business get about **3x the included usage of GPT-6.2 Astra** on the same plan at Standard speed. Purchased credits cost the same per token as 6.2. Fast mode supported; **Ultrafast is not** supported by 6.3.
- "Ultra" in **Codex** uses subagents; on Pro the ChatGPT reasoning slider's top level is called "Pro", in Codex "Ultra." Persistent mode is separate and enabled with the infinity (∞) button in Codex; it is off by default and can use substantially more tokens.
- Persistent reasoning in Responses API: beta, up to **24 hours**, background mode, hosted `clock` tool, `reasoning.experimental.persistent.deadline: "24h"`; omit reasoning effort; not with multi-agent.
- API tools: web_search, video_read, file_search, image_generation, code_interpreter, hosted_shell, apply_patch, skills, computer_use, mcp, tool_search.
- Official "Where it shines" includes **video and animation**: movement more natural, scenes follow storyboard more closely, finer control over pacing and shot details.
- Official architectural visualization case study: Astra in Codex builds editable Blender scenes via `bpy`, renders previews, inspects renders, iterates, produces a 30s camera tour at 1080p (900 frames, Cycles), storyboards from Blender/Unreal stills, and an Unreal Engine 5 walkthrough. It uses a floor plan before modeling; keeps backups; checks geometry; runs Blender headless. This is a strong model for the storyboard → 3D scene → camera/animatic → final render → storyboard/export pipeline.

Primary URLs:
- https://learn.chatgpt.com/docs/whats-new/gpt-63-astra
- https://developers.openai.com/api/docs/models/gpt-6.3-astra
- https://developers.openai.com/api/docs/guides/tools-video-understanding
- https://developers.openai.com/api/docs/guides/audio-understanding
- https://developers.openai.com/api/docs/guides/persistent-reasoning
- https://learn.chatgpt.com/docs/long-running-work
- https://learn.chatgpt.com/docs/models
- https://learn.chatgpt.com/blog/architectural-visualization-with-astra
- https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt
- https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol (for 6.2)

### Sora / cameo / story mode

- **Sora web and app were discontinued 26 April 2026; Sora API 24 September 2026.** No replacement listed on OpenAI's deprecation page. Source: https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- Sora 2 had **Cameo** (create an avatar of yourself) and later **character cameos**; the Sora app also had storyboard/remix/stitching features. "Cameo" is a Sora-era feature, not an Astra feature. Source: Engadget, 30 Oct 2025, https://www.engadget.com/ai/openais-character-cameos-will-let-you-put-pets-and-original-personas-in-sora-videos-123043189.html
- **No official "Story mode" or "Cameo" feature is documented for GPT-6.3 Astra** as of 18 Dec 2026. Treat "story mode → storyboard → characters → full video → audio → cameo → effects → cut" as a **production pipeline to build with Astra**, not a stock Astra UI mode. This is the key correction to make in the curriculum.
- ChatGPT can still make code-rendered videos and can use external MCP servers (e.g., Shotstack, Picsart) to call third-party image/video/audio models. These are third-party, not OpenAI-verified, with separate costs/permissions.

### Older models

- **GPT-6.2 Astra** (17 Nov 2026): text + image input, text output; no audio/video input; no video_read; no persistent reasoning. Same 1.05M context and $8/$40 base pricing. Multi-agent beta. Source: https://developers.openai.com/api/docs/models/gpt-6.2-astra
- **GPT-6 Astra** (Sep 2026): text + image input; no audio/video understanding; $10/$50; computer use/cyber focus. Source: https://developers.openai.com/api/docs/models/gpt-6-astra
- **Sora 2 / Sora app**: diffusion video generation with storyboards/cameos; retired. Not a predecessor of Astra's code-driven pipeline; a different paradigm.
- Dedicated video models in the same period (for comparison only; verify current availability): Google Veo 3.1, ByteDance Seedance 2.0/2.5, Kling 4.0, Wan 3.0 Prime, MiniMax H3. These generate pixels directly and are typically used for photoreal/live-action-style footage. Sources: Shotstack (Nov 2026) and Versely blog list them. Avoid making unverified quality claims.

### Community/practical evidence

- Simon Willison, 13 Dec 2026: Astra in ChatGPT Work/Ultra generated six reference images via `image_gen`, then wrote a custom animation engine (1,635 lines C++, 660 Python, 158 JavaScript), used CMU Flite TTS and FluidSynth music, and FFmpeg/Node captions to produce a 30s video. https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
- 36kr, 14 Dec 2026: code-driven 3D worlds in Blender/Three.js; examples include 53-minute video, game, and architectural reconstruction; LLM + code/tools vs diffusion; "generate a world you can revisit, not a one-off video." https://eu.36kr.com/zh/p/4111869452637833
- Huawei Cloud community guide (16 Dec 2026): practical Blender headless + Cycles + AgX workflow; 3 stages — 32-sample 720p animatic, 2–3 still keyframes per look-dev pass, final 1080p/4K; use `video_read` for QC; keep under 272k context. This is community guidance, not official. https://bbs.huaweicloud.com/blogs/564742
- Picsart MCP (15 Dec 2026): Astra is the planning layer; Picsart models render; up to 8 reference images; 1M context; 5 thinking levels. https://picsart.com/blog/gpt-6-3-astra-in-picsart/
- Shotstack (Nov 2026): Sora gone; ChatGPT alone can code-render simple videos; connect Shotstack MCP to render/edit and generate clips; lists Seedance 2.0/2.5, Wan 3.0 Prime, MiniMax H3, Gemini Omni Flash 1.1; 8s clip quote 15.17 credits. https://shotstack.io/learn/can-chatgpt-make-videos/

## Deliverable constraints

- Evidence must be accurate and dated; distinguish official documentation, reputable reporting, community tutorials, and speculation.
- Do not claim Astra natively renders video, has a built-in Story mode, has a built-in Cameo, clones voices, or makes photoreal human actors.
- Explicitly label the "story mode" as a production framework the curriculum builds; explain how it maps to legacy Sora concepts and current tools.
- Include consent, likeness, disclosure, copyright/licensing, and cost guardrails.
- The final deliverable should be useful to a creator, editor, marketer, or educator: concrete prompts, templates, checklists, labs, and an assessment rubric.

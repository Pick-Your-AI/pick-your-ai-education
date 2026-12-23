# Evidence audit — GPT-6.3 Astra, video and creative workflows

**Prepared:** 18 December 2026 · **All URLs accessed:** 18 December 2026 · **Scope:** source pack for `astra-video-curriculum`; no hands-on testing.

**Method and labels.** Official docs (Markdown twins where offered) plus reporting, vendor and community sources. **[O]** official OpenAI; **[R]** reporting or named creator; **[C]** community; **[V]** vendor; **[I]** inference. **High** = explicit in official pages I fetched; **Medium** = single reporting/vendor source or inference; **Low** = unverified or contradicted.

## 1. Headline findings and corrections to BRIEF.md

- **Case-study vintage.** "Architectural visualization with Astra" names no version or date. A 28 Sep 2026 36kr/新智元 piece describes the same Solace project as GPT-6 Astra (API release 3 Sep 2026). Use it for the Astra workflow, not as a 6.3 deliverable. [O][R] (S19, S26)
- **Codex context.** 6.3 defaults to 272,000 tokens in Codex (configurable to 872,000); the API is 1,050,000. "Stay under 272k" is the API long-context threshold and Codex default, not a hard cap. (S7)
- **3× usage.** Plus/Pro/Business Standard and Premium only, vs 6.2 Astra at Standard; not Enterprise/Edu/API. Credit rates are unchanged. (S9)
- **ChatGPT surface.** Video/audio understanding is Work/Codex, not Chat. Video is documented for Plus/Pro/Business/Enterprise (Edu not listed); Chat transcribes with GPT-6 Instant (6 min); GPT-6.2 in Chat has no audio understanding. (S11, S12)
- **Sora dates.** 24 Mar 2026 was the deprecation notice; web/app ended 26 Apr, API 24 Sep 2026; no one-to-one replacement. Huawei's "March shutdown" is wrong. [O] (S13, S14)
- **Persistent mode and labels.** Codex desktop (off by default, ∞, fixed effort) and Responses API beta (24 h). ChatGPT Pro shows "Pro"; Codex shows "Ultra" (subagents); Ultrafast is separate. Simon Willison's "Ultra in Work" is label drift. [O][R] (S6, S9, S10)
- **"53-minute video" is a 53-minute build.** Feng Ji's short "Almost" was made in 53 minutes in Ultra, with Blender code plus synthesized music. The cited 14 Dec 36kr article does not contain the 53-minute item, a game or an architectural reconstruction; it covers Sagrada Família (~20 h), Ricouard's proton-to-data-centre shot, and the author's watch/Shanghai tests. (S25, S30)
- **Reported, not independently verified:** "25% faster", "18M views", a 4K Yuanmingyuan short (92.5 s, reportedly 24 h and 3B tokens). LVBench 89.5→90.6 and $5.11→$0.26 are relayed from an OpenAI launch-post chart (Apidog); not independent, and not a general per-video price. [R] (S25, S30, S31)

## 2. Claim / evidence / source / confidence

### 2.1 Capabilities, limits and modes

| Claim | Evidence | Source | Confidence |
| --- | --- | --- | --- |
| Release | 11 Dec 2026 in ChatGPT, Codex and API; model ID `gpt-6.3-astra`; "most capable... coding, visual design, analysis." | S1, S2, S15 | High |
| Modalities and size | Text/image/audio in → text out; 1.05M context; 922k max input; 128k max output; cutoff 18 May 2026. | S2 | High |
| Video understanding | Native `video_read`; agentic segment reads (hosted via Files or client-side); only 6.3 in Responses; asks for frames/audio and can revisit; no separate fee; frames are image tokens, audio 20 tokens/s. | S3, S8 | High |
| Audio understanding | Direct `input_audio`; speech/music/background; 20 min and 100 MiB per recording; 64 MiB decoded/request; only 6.3 in Responses; ~1,200 billed input tokens/min. | S4 | High |
| No generation endpoints | For `gpt-6.3-astra`: images gen/edit, Videos, speech, transcription, translation, Realtime, Assistants and fine-tuning unsupported; Chat Completions, Responses, Batch supported. | S2 | High |
| Tools | `video_read`, `image_generation`, `code_interpreter`, `hosted_shell`, `apply_patch`, `skills`, `computer_use`, `mcp`, `tool_search`, `web_search`, `file_search`. Images come from OpenAI image models (GPT-Image-2.6, 4 Nov), not Astra output. | S2, S15 | High |
| Official video claim | "Where it shines" lists video and animation: movement more natural, scenes follow the storyboard more closely, finer pacing and shot details. Qualitative; no public benchmark in the docs fetched. | S1 | High (quote), Low (outcome) |
| ChatGPT video limits | MP4/WebM up to 512 MB; not in Temporary Chat/Lockdown; no EKM-encrypted files; may inspect only parts; timestamps/transcripts may err. | S11, S12 | High |
| API price and speed | $8 in/$40 out/$0.40 cached; cache writes $10 (30 min)/$20 (12 h); >272k input: $16/$0.80/$60 for the entire request; Batch 50%; Fast 2×; Ultrafast unsupported (6.2 Astra/Sol and 6.0 Astra support it). | S2, S8 | High |
| Reasoning labels | API low/medium/high/xhigh/max; ChatGPT Light/Medium/High/Extra High/Max; Pro-plan top "Pro"; Codex "Ultra" = subagents. | S2, S7, S9, S10 | High |
| Persistent reasoning | API beta: `reasoning.experimental.persistent.deadline: "24h"`, background, hosted `clock`, omit effort; not with multi-agent/Conversations/truncation. Codex desktop: off by default, ∞, fixed effort, more tokens; waits for input; CLI docs say `/goal`. | S5, S6 | High (desktop), Medium (CLI) |
| Included usage | ~3× GPT-6.2 Astra on Plus/Pro/Business Standard and Premium at Standard; 5-hour+weekly or weekly only; purchased credits unchanged. | S8, S9, S10 | High |
| Codex vs ChatGPT | 6.3 in both; Codex is a separate view with local folders, terminal, subagents; ChatGPT Work covers research/documents; audio/video understanding in Work/Codex. | S1, S9, S11 | High |
| Availability | Plus/Pro/Business/Enterprise/Edu; rollout varies; UAE-inference workspaces excluded in Work/Codex; Codex CLI ≥0.177.1. | S9, S10 | High |

### 2.2 Workflow, Sora-era and third-party evidence

| Claim | Evidence | Source | Confidence |
| --- | --- | --- | --- |
| Official case study | Solace, GPT-6 Astra-era: `bpy`; floor plan before modelling; backup; headless Blender (`--python`); preview inspection; 30 s/1080p tour, 900 frames at 30 fps, four takes, camera 1.65 m, 24–26 mm; UE5 via FBX+JSON; storyboards from renders. Caveats: concept plan needs professional review; checks are not certification. | S19, S26 | High (content), Medium (version) |
| Simon Willison, 13 Dec | 30 s; six `image_gen` triptychs; custom engine (1,635 C++/660 Python/158 JS); Flite TTS; FluidSynth score; Node captions; FFmpeg; 900 frames; "Astra Ultra" in ChatGPT iOS Work. Caveats: Blender kākāpō only modelled in-shot parts; memory injected context. | S23, S24 | High |
| 36kr, 14 Dec | Code-driven 3D (Blender/Three.js); own watch ad and Shanghai street with no image/video model calls; editable "Great wheel"; reusable camera/taxi paths; Sagrada Família ~20 h; "generate a world" thesis. | S25 | Medium–High |
| Huawei guide, 16 Dec | Headless Cycles+AgX; 32-sample 720p animatic; 2–3 stills per look-dev; final 1080p/4K; `video_read` QC; stay under 272k. Advice, not official; Sora-date error; promotes an aggregator. | S27 | Medium (advice), Low (errors) |
| Picsart (15 Dec) and Shotstack (Nov) | Picsart: Astra plans/outputs text, Picsart renders; up to 8 images, 1M context, five thinking levels; one Picsart credit balance. Shotstack: vendor tests with GPT-6 (Nov 2026); code-only simple videos; no sandbox network; 8 s Seedance 2.0 quote 15.1696 credits; render 0.13; credits spent without confirmation. Both third-party; custom MCPs are not verified by OpenAI. | S28, S29, S35 | Medium |
| Sora 2 | 30 Sep 2025 video+audio model and app; self-cameo at launch; character cameos 30 Oct 2025; Storyboards for Pro on web 16 Oct 2025 (15 s all, 25 s Pro); stitching/remix; Cameo app sued OpenAI. | S20, S21, S22 | High |
| Feng Ji short, 15 Dec | "Almost" built in 53 min in Ultra via Blender code plus synthesized music; one-shot, no external video API (creator's account via ETtoday); quoted expert says visual detail still trails dedicated video models. | S30 | Medium |
| No Story mode or Cameo | Absent from 6.3 docs and tools; "storyboard" appears only as an assembled artifact in Solace; cameo/storyboard are Sora-era names. | S1, S2, S11, S12, S21, S22 | High (documented absence) |

## 3. Version comparison

| Product | Status | Paradigm | In → out | Video/audio | Price and limits |
| --- | --- | --- | --- | --- | --- |
| **GPT-6.3 Astra** | 11 Dec 2026; active | Plans, codes and calls tools | Text/image/audio → text | Reads video via `video_read`; audio direct; no pixel, speech or audio output | $8/$40; 1.05M/922k/128k; Fast only; persistent API 24 h and Codex; 3× 6.2 usage |
| **GPT-6.2 Astra** | 17 Nov 2026; active | Reasoning for coding, computer use, documents | Text/image → text; audio/video unsupported | No `video_read` or audio input; image generation via tool | $8/$40; same context; multi-agent beta; Ultrafast; no persistent; about one-third 6.3 included usage |
| **GPT-6 Astra** | 3 Sep 2026; active | Reasoning, computer use, research | Text/image → text | No 6.3 audio/video tools; image generation via tool | $10/$50; 1.05M; cutoff 30 Apr; Ultrafast |
| **Sora 2 / Sora app** | 30 Sep 2025; retired 26 Apr and 24 Sep 2026 | Video generation plus social app | Text/image → video with synchronized audio | Native video/audio; cameo, storyboards, remix, stitching | 15 s all, 25 s Pro web (Oct 2025); `sora-2`, `sora-2-pro`; no replacement |
| **Dedicated video models** (examples) | 2025–26; vary | Pixel video generation | Text/image → video (some with audio) | Generate clips directly; outside OpenAI API | Kling 4.0: 30 s native, 30 Sep 2026; Seedance 2.5 and Veo 3.1 docs current; Shotstack listed Seedance 2.0/2.5, Wan 3.0 Prime, MiniMax H3, Gemini Omni Flash 1.1. Limits/prices vary; no quality comparison here |

Sources: S2, S8, S13, S14, S16–S18, S20, S32–S34. Availability/specs vary; verify at delivery; the last row is a category, not a quality ranking.

## 4. Why "Story mode" and "Cameo" are not native Astra features

No OpenAI page reviewed uses "Story mode" for Astra; its documented I/O is text out plus tools. The only concrete storyboard artifact in the Astra material reviewed is the assembled two-board artifact in Solace—a large exterior plus six labelled views from rendered stills—not a UI mode. Sora's actual feature was **Storyboards** (16 Oct 2025, Pro web). "Story mode" is curriculum/industry shorthand. [O][R][I]

**Cameo** is a Sora-app feature: self-avatar at Sora 2's launch, character cameos on 30 Oct 2025 (pets, doodles, personas, objects; upload a short video; permissions; tag). Sora is retired; current Astra docs carry no cameo, avatar or likeness-registration feature. The name also drew a trademark suit from the Cameo app. [R]

So the chain is a production framework to build, not a stock Astra mode. Indicative mapping (**my inference**, not OpenAI docs):

| Stage | Legacy Sora concept | Astra-era way to build it |
| --- | --- | --- |
| Storyboard | Sora Storyboards | Shot list and boards in text; stills via image generation or Blender; no mode switch |
| Characters | Sora cameo | Reference sheets and 3D models; no Astra cameo; consented likeness only |
| Full video | Sora generation | Code-rendered (Blender/Three.js) or third-party clips via MCP |
| Audio | Sora 2 synchronized audio | TTS/music tools, code or FFmpeg; Astra outputs text; audio understanding for QC |
| Cameo | Sora cameo | Not available as an Astra feature; consented reference/likeness workflows only |
| Effects/cut | Sora remix/stitching | Blender/FFmpeg/Remotion or an editor MCP (Shotstack, Picsart) |

## 5. Do not claim

- Astra natively generates video/MP4, images, speech or audio, transcribes, or clones voices. It outputs text; the endpoints above are unsupported. Image creation is a hosted tool using OpenAI image models; ChatGPT Voice is separate.
- There is an Astra/ChatGPT "Story mode" or "Cameo"; or that Sora's "Storyboards" is officially called "Story mode".
- Sora is still available, or Astra is its official one-to-one replacement. It is retired; the deprecations page says "No one-to-one replacement."
- The Solace case study was made with 6.3; or Feng Ji's item is a 53-minute video (it is a 53-minute build).
- Codex gives 1.05M tokens by default, or 272k is a hard cap (default 272k, configurable to 872k; API 1.05M).
- 3× usage applies to all plans, or credits became cheaper (not Enterprise/Edu/API; rates unchanged).
- Picsart or Shotstack is an OpenAI-verified integration. Custom MCP servers "are not developed or verified by OpenAI"; mind prompt-injection, data sharing, write actions and separate billing.
- Astra beats dedicated video models on quality. Official claims are qualitative; one quoted expert disagrees on visual detail.
- The $0.26 figure is a general price for analysing an hour of video. It is an estimated cost per answer on OpenAI's LVBench chart, as relayed by Apidog.
- Huawei's Sora "March 2026" shutdown or Sora dates. Use OpenAI's.

## 6. Still to check

- Solace publication date and authorship, and whether a 6.3 rerun exists (Ricouard named by 36kr; blog undated and version-agnostic).
- Persistent mode in Codex CLI/IDE (docs promise desktop; CLI says `/goal`); video understanding for Edu (help omits it); rollout and Work-vs-Codex access.
- Whether Picsart's 8-image and five-level limits are Picsart-side or API-side; OpenAI's model page states no such caps.
- Reported figures: "25% faster", "18M views", 92.5 s/24 h/3B tokens, Sagrada ~20 h, LVBench setup; get originals.
- API hosted video size/duration: the guide gives per-image and inline limits only; the 512 MB figure is ChatGPT-specific.
- Dedicated-model availability/pricing; absence claims ("no Story mode/Cameo/voice cloning") are search-based, not universal proof.

## 7. Sources (all accessed 18 Dec 2026)

- **S1** GPT-6.3 Astra — What's new, OpenAI Learn, 11 Dec 2026. https://learn.chatgpt.com/docs/whats-new/gpt-63-astra
- **S2** GPT-6.3 Astra model page. https://developers.openai.com/api/docs/models/gpt-6.3-astra
- **S3** Video understanding guide. https://developers.openai.com/api/docs/guides/tools-video-understanding
- **S4** Audio understanding guide. https://developers.openai.com/api/docs/guides/audio-understanding
- **S5** Persistent reasoning guide. https://developers.openai.com/api/docs/guides/persistent-reasoning
- **S6** Long-running work (Persistent mode). https://learn.chatgpt.com/docs/long-running-work
- **S7** Models guide. https://learn.chatgpt.com/docs/models
- **S8** Pricing. https://learn.chatgpt.com/docs/pricing
- **S9** Agentic tools in ChatGPT. https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt
- **S10** Choosing a model in ChatGPT. https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt
- **S11** Uploading files, audio, and videos to ChatGPT. https://help.openai.com/en/articles/8555545-uploading-files-audio-and-videos-to-chatgpt
- **S12** Analyze uploaded videos with Video Understanding. https://help.openai.com/en/articles/20001708-analyze-uploaded-videos-with-video-understanding
- **S13** What to know about the Sora discontinuation. https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation
- **S14** Deprecations (Sora 2 and Videos API rows). https://developers.openai.com/api/docs/deprecations
- **S15** API changelog. https://developers.openai.com/api/docs/changelog
- **S16** GPT-6.2 Astra model page. https://developers.openai.com/api/docs/models/gpt-6.2-astra
- **S17** GPT-6 Astra model page. https://developers.openai.com/api/docs/models/gpt-6-astra
- **S18** GPT-6.2 what's new, 17 Nov 2026. https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol
- **S19** Architectural visualization with Astra (blog, undated). https://developers.openai.com/blog/architectural-visualization-with-astra · https://learn.chatgpt.com/blog/architectural-visualization-with-astra
- **S20** Sora 2 is here, 30 Sep 2025. https://openai.com/index/sora-2/
- **S21** Engadget (30 Oct 2025). https://www.engadget.com/ai/openais-character-cameos-will-let-you-put-pets-and-original-personas-in-sora-videos-123043189.html
- **S22** Dataconomy (16 Oct 2025). https://dataconomy.com/2025/10/16/openais-sora-2-now-makes-25-second-videos/
- **S23** Simon Willison (13 Dec 2026). https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
- **S24** Simon Willison, zero-likes repository. https://github.com/simonw/zero-likes
- **S25** 36kr English (14 Dec 2026). https://eu.36kr.com/en/p/4111869452637833
- **S26** 36kr/新智元 (Chinese), Solace as GPT-6 Astra, 28 Sep 2026. https://eu.36kr.com/zh/p/4001548184506246
- **S27** Huawei Cloud community, Blender headless guide, 16 Dec 2026. https://bbs.huaweicloud.com/blogs/564742
- **S28** Picsart (15 Dec 2026). https://picsart.com/blog/gpt-6-3-astra-in-picsart/
- **S29** Shotstack (16 Nov 2026; updated 26 Nov 2026). https://shotstack.io/learn/can-chatgpt-make-videos/
- **S30** ETtoday (15 Dec 2026). https://www.ettoday.net/news/20261215/3289013.htm
- **S31** Apidog (12 Dec 2026). https://apidog.com/blog/gpt-6-3-astra-video-understanding/
- **S32** Kling, "Introducing Kling 4.0", 30 Sep 2026. https://kling.ai/blog/kling40-kling-visual-realism-creative-control-introducing-storytelling
- **S33** BytePlus ModelArk, Dreamina-Seedance-2.5 guide, updated 17 Dec 2026. https://docs.byteplus.com/en/docs/modelark/seedance-2-5
- **S34** Google Cloud, Veo 3.1 documentation. https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate?hl=en
- **S35** OpenAI MCP guide ("Risks and safety"). https://developers.openai.com/api/docs/mcp

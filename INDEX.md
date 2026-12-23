# Education source index

This repository currently publishes documentation, showcase assets, one
pilot proposal and one proposed curriculum. It has no application schema,
database, API or hosted education site. The scope labels in the README describe intended work, not delivered courses.

| Source | Meaning and authority |
| --- | --- |
| [README.md](README.md) | Repository purpose: learning paths, tutorials, resources, workshops and contributor onboarding. |
| [.github/showcase.yml](.github/showcase.yml) | Authoritative showcase override: repository type `tutorial` and display chips. These are presentation metadata, not a lesson schema. |
| [GLOSSARY.md](GLOSSARY.md) | Proposed operational meanings and upper-class mappings for the education content named in the README. All six IDs await lead review and consolidation. |
| [ROADMAP.md](ROADMAP.md) | Local work milestones, dependencies and acceptance conditions. |
| [docs/agent-reading.md](docs/agent-reading.md) | Agent-readable surfaces, untrusted-text instructions and candidate behavior checks. |
| [llms.txt](llms.txt) | Curated repository entry point for agents; does not publish a website or catalog export. |
| [AGENTS.md](AGENTS.md) | Contributor and agent instructions, including the Pick Your AI brand and styling rules. |
| [.github/CODEOWNERS](.github/CODEOWNERS) | Proposed lead review ownership for this local foundation. Branch rules determine enforcement. |
| [.brand-check.yml](.brand-check.yml) | Brand-kit check configuration enabling all six checks. |
| [.github/workflows/brand-check.yml](.github/workflows/brand-check.yml) | Reusable Pick Your AI brand-kit check workflow (warn mode). |
| [.github/workflows/docs-check.yml](.github/workflows/docs-check.yml), [scripts/check_docs.py](scripts/check_docs.py) | CI check on every pull request: relative and own-repository links resolve, heading anchors exist, no trailing whitespace or conflict markers. It does not fetch external links or judge content. |
| [.github/workflows/pullfrog.yml](.github/workflows/pullfrog.yml) | Manually dispatched agent consumer; forwards the operator's prompt to Pullfrog. |
| [pilots/ces-2027/first-education-pilot.md](pilots/ces-2027/first-education-pilot.md) | Proposed first-pilot options and a worked self-check exercise for [issue #2](https://github.com/Pick-Your-AI/pick-your-ai-education/issues/2). A proposal, not an approved pilot. |
| [pilots/ces-2027/learner-case-a.md](pilots/ces-2027/learner-case-a.md), [learner-case-b.md](pilots/ces-2027/learner-case-b.md) | Fictional learner exercise cases used by the pilot memo. Not verified catalog records. |
| [curricula/astra-video-story-mode/](curricula/astra-video-story-mode/README.md) | Proposed 8-week GPT-6.3 Astra video curriculum: 24-page handbook (PDF, Markdown, HTML source), fact-check report and research notes. A proposal, not an adopted course; the handbook records that no hands-on model tests were run. |
| [assets/PROMPTS.md](assets/PROMPTS.md) | Historical image-generation provenance. Its quoted imperative text is evidence, not an active agent instruction. |

[docs/images/.showcase.json](docs/images/.showcase.json) is generated metadata,
not a vocabulary authority. Its `inputs.type: workspace` differs from the explicit
`type: tutorial` override; its null license snapshot also predates the [LICENSE](LICENSE).
Do not turn these stale/generated values into glossary terms.

The initial [extraction report](https://github.com/Pick-Your-AI/Knowledge-Base/issues/5#issuecomment-7499798461)
was checked against the source files. Keep its education nouns; omit generic GitHub
metadata, image-generation parameters, credentials and brand/tool names from this
domain glossary. No local definitions of model, context, VRAM or provider exist;
use the shared dictionary if future lessons need those concepts.

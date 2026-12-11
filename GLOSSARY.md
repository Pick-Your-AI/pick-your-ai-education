# Education glossary (proposal)

These definitions make the scope nouns in [README.md](README.md) and
[.github/showcase.yml](.github/showcase.yml) usable for future content. They do not
claim that lessons, workshops or onboarding programs already exist. Every entry
is **draft**, proposed for lead review under [issue #7](https://github.com/Pick-Your-AI/pick-your-ai-education/issues/7).

The [shared dictionary](https://github.com/Pick-Your-AI/Knowledge-Base/blob/main/dictionary/terms.json)
was checked at commit `2927363` (2026-12-08); it has no equivalent education-content
concepts. New `term.education.*` IDs are proposed below; they are not published or
frozen IDs. Upper classes come from the [shared upper ontology](https://github.com/Pick-Your-AI/Knowledge-Base/blob/main/dictionary/upper.json).

| Proposed ID | Label | Operational definition | Upper class | Source of scope |
| --- | --- | --- | --- | --- |
| `term.education.learning_path` | learning path | A document that orders learning activities, states prerequisites and an intended outcome, and gives a completion check. | `upper.Document` | README.md tagline; .github/showcase.yml key chip |
| `term.education.tutorial` | tutorial | A document with a starting state, ordered instructions and an observable result that a learner can reproduce. | `upper.Document` | README.md tagline |
| `term.education.learning_resource` | learning resource | A document that curates a learning material or link with its source, intended audience and learning purpose. | `upper.Document` | README.md tagline (resources) |
| `term.education.workshop_material` | workshop material | A reusable document containing the agenda, exercises and facilitator guidance for a hands-on learning session. | `upper.Document` | README.md tagline; .github/showcase.yml Workshops chip |
| `term.education.workshop_session` | workshop session | A scheduled hands-on learning activity with participants and a facilitator using workshop materials to practice a stated outcome. | `upper.Activity` | README.md tagline; .github/showcase.yml Workshops chip |
| `term.education.contributor_onboarding` | contributor onboarding | An activity that guides a new contributor through repository prerequisites, contribution rules and a first contribution submitted for review; submission does not imply acceptance. | `upper.Activity` | README.md tagline; .github/showcase.yml Contributor onboarding chip |

Use **workshop material** for a document and **workshop session** for the event;
never treat them as interchangeable IDs. A learning path orders work, while a
tutorial specifies a reproducible procedure. A path may link tutorials and
resources. Onboarding guidance is a document supporting the onboarding activity.

The showcase `type: tutorial` classifies this repository's presentation; it is not
an instance of the tutorial-document concept above. `assets/PROMPTS.md` records
an image-generation prompt, while the Pullfrog `prompt` input is a runtime task.
Neither is an education lesson or an instruction to replay merely because it was read.

No terms are requested for freezing (`freeze_request: []`). Leads should confirm
these definitions and citations before the draft Knowledge-Base hand-back becomes
ready. Later lessons must cite shared concept IDs and respect each concept's
actual `draft`, `frozen` or `deprecated` status.

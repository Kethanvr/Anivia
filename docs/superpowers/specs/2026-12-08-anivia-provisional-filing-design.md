# ANIVIA Provisional Filing Package Design

## Intent

Prepare the ANIVIA repository for an Indian provisional patent filing while the physical product is still being developed. The package must describe the proposed technical system honestly, preserve the existing three-document layout, and record the official Indian filing requirements used to make the conversion.

## Approaches

| Approach | Benefits | Drawbacks | Cost/risk | Decision |
|---|---|---|---|---|
| Convert the existing main specification in place | Preserves the three root LaTeX files and existing links; lowest maintenance | The current claim text must be clearly labelled as draft material for the later complete filing | Low cost; moderate risk of confusing provisional and complete language if labels are missed | **Selected** |
| Add a separate provisional source and keep the complete draft | Best separation between filing stages | Adds a fourth root source/PDF and duplicates long technical content | Higher maintenance and document drift | Not selected |
| Keep the complete draft unchanged and create a provisional package under `docs/` | Preserves the current complete draft | Filing version is less visible and the root package becomes harder to understand | Moderate maintenance and review risk | Not selected |

## Selected design

- Change the main Form 2-style preamble to the Indian provisional wording: “The following specification describes the invention.”
- Retain the detailed technical disclosure, architecture, operating states, Pet Passport, event records, and figures because a provisional should establish the disclosed technical foundation.
- Rename the formal claim section to draft protection themes and state that the claims are for later complete-specification drafting; do not present the document as an already filed or granted patent.
- Keep the approved title: “ANIVIA – Battery-Aware Pet Wellness Wearable with Digital Pet Passport.”
- Add a filing checklist under `docs/filing/` covering Form 1, Form 2, abstract, drawings, Form 3, Form 5, Form 26, applicant/inventor details, fee, digital signature, and the 12-month complete-specification deadline.
- Link only to official IP India sources for rules and forms.

## Indian-rule references checked

- [IP India filing process](https://ipindia.gov.in/page-content/filing-process-1): Form 1, Form 2, abstract, drawings where applicable, and Form 26 when using a patent agent.
- [Patents Act, Section 9](https://www.ipindia.gov.in/acts/patent-act-1970/section-9): complete specification after a provisional filing within twelve months.
- [Patents Act, Section 10](https://www.ipindia.gov.in/acts/patent-act-1970/section-10): specification contents and drawings.
- [Patent Rules, Rule 13](https://ipindia.gov.in/acts/patent-rules-2003/rule-13): Form 2 and reference signs for drawings.
- [Patent Rules, Rule 15](https://ipindia.gov.in/acts/patent-rules-2003/rule-15): drawings accompany the specification and should be clear and durable.
- [IP India forms and official fees](https://www.ipindia.gov.in/patents-before-you-apply-forms-official-fees): current official forms and fee source.

## Non-goals

- This change does not file anything with IP India.
- This change does not decide ownership, inventorship, or patentability.
- This change does not replace formal patent-agent review.
- Formal patent drawing sheets remain a later task; the existing technical figures remain explanatory figures for the draft.

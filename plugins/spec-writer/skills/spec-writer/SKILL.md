---
name: spec-writer
description: "Convert vague requirements into structured technical specs (functional, non-functional, data models, API contracts, edge cases, acceptance criteria), or write a program spec / プログラム仕様書 from existing code in a house template with status, drift and review passes."
---

# Spec Writer

## When to Invoke

**Triggers:** "write a spec for", "turn this into a spec", "document this feature", "what should the spec say", "design doc", "spec review", "program spec", "プログラム仕様書" (→ Program Spec Mode)

**Prerequisite:** Gather the 6 pre-spec answers before writing. If any are missing, ask — one at a time. A spec for a misunderstood problem is worse than no spec.

**Workflow Rule:** Always let the user review the plan/draft before creating the final document. Send the plan MD file (or summary) first, wait for explicit approval ("looks good", "proceed", "create it"), then execute. This applies to spec documents, program design docs, and any multi-section documentation deliverable. Never create the final output without user sign-off on the plan.

---

## Pre-Spec Questions

Gather these before starting. If any are missing, ask — one question at a time:

1. **What problem does this solve?** (user need, not technical solution)
2. **Who uses this?** (user type, system actor, or downstream service)
3. **What's the happy path?** (most common usage scenario)
4. **What are the hard constraints?** (performance, security, compatibility, regulatory)
5. **What's explicitly out of scope?**
6. **What already exists that this integrates with?**

---

## Standard Spec Structure

Use `references/spec-template.md` for the full template. Core sections:

1. **Overview** — problem statement, solution summary, explicit scope (in/out)
2. **Functional requirements** — use cases (UC-01 format: actor, precondition, flow, postcondition, exceptions), business rules
3. **Non-functional requirements** — performance, availability, security, scalability with measurable targets
4. **Data model** — entities, relationships, validation rules
5. **API contract** — endpoints, request/response schemas, error codes
6. **Edge cases** — explicit table of edge inputs and expected behaviors
7. **Acceptance criteria** — testable done-conditions
8. **Open questions** — owned, with target resolution
9. **Dependencies and risks** — external dependencies, technical risks, mitigations

---

## Program Spec Mode (design doc for code that already exists)

**Triggers:** "program spec", "プログラム仕様書", "program design doc", "write the spec from the code", a spec owed by a WBS/review step after coding started.

Different job from a new-feature spec: the code is the source of truth and the doc records it. Docs, tickets and design notes are claims to check, not facts.

1. **House format first.** Find the team's blank template, its checksheet, and one or two recent specs the team actually wrote. Map template chapters to content; add chapters only where the team's recent specs do (e.g. 影響範囲, 未確定事項). Plan → user approval before writing (Workflow Rule above).
2. **Read code, then docs.** Dump the public surface (types, members, exports) across every project, then read the flow files end to end: entry point, request pipeline, worker, client SDK. A grep hit is not a read.
3. **Status column on everything.** `built` / `works only with fix` / `design (not built)`. Mark `built` only when the path runs on a clean checkout: check uncommitted patches, known-broken paths, `NotImplementedException` stubs, unregistered classes.
4. **Drift goes in the open-issues table, never smoothed over.** Every doc-vs-code mismatch (names, keys, limits, defaults, formats) gets a row with current state and owner. Prose describes the code.
5. **Trace error codes to what the caller sees.** For each code: where it's thrown, what status/body leaves the server, and what the client actually receives (lost CORS headers, connection reset mid-upload, bodyless rate-limit responses all turn coded errors into "unknown"). Add a "caller sees" column.
6. **Pin terms.** Define each term once in the glossary, ban loose short forms (e.g. bare "packet" when two packet kinds exist), then grep the doc for stray uses.
7. **Diagrams:** class diagram + lifecycle table (who creates, who disposes, what state) and one sequence per main flow. Mermaid in markdown; render to PNG only for docx.
8. **Checksheet pre-fill:** fill only the author's pre-check column, with section references in remarks; leave reviewer columns blank. Copy the exact glyph the sheet's formulas count (○ U+25CB vs ◯ U+25EF). Report template formula bugs, don't fix them.
9. **Review pass before handover**, in this order: fact-check (every number, name, default and limit traced to a source line), engineering lens (data paths, memory bounds, failure modes, concurrency), stakeholder lens (who owns the deliverable, how open issues read to leaders), then slop. Slop detectors don't handle CJK, so read Japanese by hand.
10. **English companion** when the user asks: same structure, one line stating the original-language doc is authoritative.
11. **Handover:** writing someone else's deliverable → it goes to that owner first as their draft, not to leaders. Outward text (ticket notes, chat) goes through the repo's outward gate; publish or send only on an explicit go each time.

Project-specific paths, templates and posting steps live in a repo-local skill, not here.

---

## Spec Quality Gates

Before marking a spec REVIEW-ready, verify ALL pass:

- [ ] Every requirement is testable (can write a pass/fail test for it)
- [ ] No ambiguous terms without definition ("fast", "soon", "large")
- [ ] Every error case has a defined behavior
- [ ] Out-of-scope is explicit (not just implied by absence)
- [ ] Non-functional requirements have measurements, not just goals
- [ ] Open questions are owned — not just listed
- [ ] A developer could implement this without asking clarifying questions
- [ ] All 6 pre-spec questions are answered

## User-Preferred Spec Style (for san)

When writing specs for this user, use the following style:

**Tone:** Professional but easy to understand — "like a drunk person would understand but still technical". Short sentences. Use simple analogies. Avoid corporate jargon.

**Structure:**
- Introduction with purpose
- Requirements (functional + non-functional)
- Architecture
- Security Plan (detailed, with threat model, controls, risks)
- Dashboard Plan (if applicable)
- Implementation Steps (phased with effort estimate)
- Risks and Mitigations (table)
- Review & Recommendations (final section with strengths, weaknesses, next steps)

**Formatting:**
- Heavy use of tables for comparisons
- Numbered steps for plans
- Pros/Cons or Strengths/Weaknesses section
- Clear "Would you like me to..." call to action at the end

**Template:** Use `references/san-technical-spec-template.md` for this style.

This style has been refined over multiple iterations and is the user's strongly preferred format for technical documents. Always default to this for san unless explicitly told otherwise.

---

## Spec-Codebase Validation Gate (for existing specs)

When reviewing a spec that was drafted BEFORE the codebase was audited, or when the codebase has evolved since the spec was written, run this gate before any implementation:

**Validation checklist:**
- [ ] **Enum drift** — Spec string-literal values match actual seed data (e.g., `"consonant-v"` vs `"consonant"`)
- [ ] **Required-field drift** — Spec `NOT NULL` / required fields actually exist in seed JSON
- [ ] **Table duplication drift** — Spec's "new" table doesn't already exist with ~80% same columns
- [ ] **Timestamp convention drift** — Spec's `DEFAULT (datetime('now'))` matches ALL existing tables
- [ ] **localStorage key drift** — Spec's defined key matches actual code's storage key
- [ ] **State hook drift** — If spec assumes a state pattern, verify the hook/component actually uses it

**Rule:** Update the SPEC to match the codebase, not the other way around, unless the codebase is clearly wrong. Specs are plans, not wishlists.

**Deliverable:** After validation, update the spec directly (patch `enum` values, add `optional` markers, replace table DDL with `ALTER TABLE`, etc.) and record in a `SPEC_REVIEW.md` or changelog. Mark validated items as ✅ in the spec's checklist.

---

## Common Mistakes

| Mistake | Why It Fails |
|---------|--------------|
| Skipping pre-spec questions | Writing a spec for the wrong problem |
| Vague requirements | Can't test or implement reliably |
| No out-of-scope section | Scope creeps during implementation |
| No edge cases | Production failures on boundary inputs |
| Missing error cases | Silent failures, corrupted state |
| Measurable NFRs absent | No way to verify the system meets requirements |

---

## Integration with Decision Log

If the spec captures a significant design choice — data model shape, API contract, error handling approach — log it as a decision record using the `decision-log` skill. The spec documents *what*; the decision log documents *why that choice over alternatives*.

**Integration pattern:**
1. Write the spec
2. Identify decisions embedded in it
3. Log each decision with reference: `See DR-NNN in decisions/decision-log.md`
4. Add decision IDs to the spec's Open Questions or Acceptance Criteria

---

## Integration with Context Manager

After a spec is finalized (status: APPROVED):
1. Note the spec in `.context/active.md` under the relevant project
2. Reference the spec path in the project's `.context/projects/{name}.md`
3. Spec files live in the project directory or a `docs/specs/` subdirectory

---

## Usage Example

**User says:** "I want a feature where users can share their practice results with other users"

**Invoke spec-writer. Ask one at a time:**
1. "What problem does sharing solve for the user?" → User wants to compete/motivate friends
2. "Who shares and who receives?" → JLPT learners sharing with study partners
3. "What's the most common sharing scenario?" → Share link to social media/DM
4. "Any hard constraints?" → Must not expose private practice data, share links must be revocable
5. "What's out of scope?" → Real-time collaboration, group challenges
6. "What does this integrate with?" → Practice session results, user profiles

**Then write the full spec using references/spec-template.md**

---

## Metadata

- **Author:** Navi (built from Navi-AI/skills/spec-writer.md)
- **Source:** Navi-AI Drive SKILLS folder
- **Installed:** 2026-04-16
- **References:** `references/spec-template.md`

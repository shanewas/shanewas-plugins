# [Feature / Component Name] — Specification

**Version**: v1.0
**Date**: YYYY-MM-DD
**Status**: DRAFT | REVIEW | APPROVED
**Author**: [name]
**Related Specs**: DR-NNN (see decisions/decision-log.md)

---

## 1. Overview

### Problem statement
[1-3 sentences: what user or system problem does this solve?]

### Solution summary
[1-2 sentences: what this feature does at a high level]

### Scope
**In scope**: [explicit list]
**Out of scope**: [explicit list — prevents scope creep]

---

## 2. Functional Requirements

### Use Cases

#### UC-01: [Use case name]
- **Actor**: [who/what initiates]
- **Precondition**: [what must be true before]
- **Flow**:
  1. [Step]
  2. [Step]
- **Postcondition**: [what's true after success]
- **Exceptions**: [what can go wrong and how it's handled]

[Repeat for each use case]

### Business Rules
- BR-01: [Rule statement — precise, testable]
- BR-02: [Rule statement]

---

## 3. Non-Functional Requirements

| Category | Requirement | Measurement |
|----------|-------------|-------------|
| Performance | [e.g., response < 500ms] | [p95 under X load] |
| Availability | [e.g., 99.9% uptime] | [monthly] |
| Security | [e.g., auth required, data encrypted] | [mechanism] |
| Scalability | [e.g., handles 10k concurrent users] | [benchmark] |
| Compatibility | [e.g., Chrome 100+, iOS 15+] | [test matrix] |

---

## 4. Data Model

### Entities

```
[EntityName] {
  field_name: type — description [constraints]
  field_name: type — description [constraints]
}
```

### Relationships
- [Entity A] → [Entity B]: [relationship type and cardinality]

### Data Validation Rules
- [field]: [rule] — [error message on violation]

---

## 5. API / Interface Contract

### Endpoint: [METHOD] [/path]

**Request:**
```json
{
  "field": "type — description"
}
```

**Response (success):**
```json
{
  "field": "type"
}
```

**Error responses:**
| Code | Condition | Response body |
|------|-----------|---------------|
| 400 | [condition] | `{"error": "..."}` |
| 401 | [condition] | `{"error": "..."}` |
| 404 | [condition] | `{"error": "..."}` |
| 500 | [condition] | `{"error": "..."}` |

---

## 6. Edge Cases

| Case | Input | Expected Behavior |
|------|-------|------------------|
| [name] | [description] | [exact expected output or behavior] |
| Empty input | — | [behavior] |
| Max input | — | [behavior] |
| Concurrent access | — | [behavior] |
| Rate limit hit | — | [behavior] |

---

## 7. Acceptance Criteria

Done when ALL are satisfied:
- [ ] [Testable criterion]
- [ ] [Testable criterion]
- [ ] All edge cases in section 6 behave as specified
- [ ] Non-functional requirements in section 3 are met under load test
- [ ] Related decisions (DR-NNN, DR-NNN) are implemented as specified

---

## 8. Open Questions

| Question | Owner | Target Resolution |
|----------|-------|------------------|
| [Question] | [who decides] | [by when] |

---

## 9. Dependencies and Risks

| Item | Type | Impact | Mitigation |
|------|------|--------|------------|
| [Dependency] | External/Internal | [what breaks if delayed] | [mitigation] |
| [Risk] | Technical/Schedule | [impact] | [mitigation] |

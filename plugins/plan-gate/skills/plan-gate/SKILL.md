---
name: plan-gate
description: Pre-flight quality gate and review audit for technical implementation plans (/plan). Run before presenting any plan to the user to guarantee 10/10 scores on Scope Discipline, Security Fundamentals, Hermetic Testing, Design Simplicity, and Specification Quality on the first attempt.
---

# Plan Quality Gate Skill (`plan-gate`)

Use this skill whenever drafting, revising, or auditing an implementation plan (`/plan`). Run this pre-flight check **before** generating the final plan artifact to ensure it achieves a 10/10 score across all five dimensions on the very first attempt.

---

## The 5-Dimension Audit Checklist

Every plan MUST be audited against these five gates:

### Gate 1: Scope Discipline (Target: 10/10)
*   **The Anti-Bloat Test**: Did the user ask for this specific feature? If NOT explicitly requested, **CUT IT**.
*   **Enforce [[keep-deliverables-simple]]**: An unused artifact or speculative feature is worse than a small one because it creates fake coverage.
*   **Enforce [[minimal-diff-discipline]]**: Less change, stable change. Smallest possible diff that solves the actual symptom.
*   **Explicit Exclusions**: The plan must clearly state what is intentionally **OUT OF SCOPE**.

### Gate 2: Security Fundamentals (Target: 10/10)
*   **Binding Interface**: Local HTTP/web control servers MUST bind strictly to `127.0.0.1`, NEVER `0.0.0.0` or `""` (prevent LAN/WiFi exposure).
*   **Host & Origin Validation**: Validate that `Host` header starts with `localhost:<port>` or `127.0.0.1:<port>`. Enforce `Origin` or `Sec-Fetch-Site: same-origin` checks on all state-mutating (POST/PUT/DELETE) requests.
*   **Strict Path Sandboxing**: Reject traversal tokens (`..`), null bytes, and Windows alternate data streams (`::$DATA`). Strictly verify `path.resolve().is_relative_to(ROOT)` and enforce an allowlist of permitted top-level directories.
*   **Subprocess Sanitization**: Never pass unvalidated user input to shells or CLI tools. Always use `--` argument separators before positional arguments and validate git commit hashes via regex (`^[0-9a-fA-F]{7,40}$`).

### Gate 3: Hermetic Testing (Target: 10/10)
*   **Zero Live Data Touched**: Automated test suites (e.g. Playwright) must **NEVER** write to, mutate, or delete live user repositories, personal notes (`~/engram`), or production databases.
*   **Isolated Sandbox Fixtures**: Always initialize a temporary directory in `os.tmpdir()` (`tmp_<name>_<random>`) populated with minimal mock fixtures, pass the sandbox path via environment variables, and guarantee deterministic teardown/cleanup in `finally`.
*   **Negative & Security Tests**: Always include explicit negative tests (path traversal rejected with 400/403, invalid Host rejected with 403, locked resource rejected with 409).

### Gate 4: Design Judgment & Simplicity (Target: 10/10)
*   Extend existing conventions, layout components, and endpoint styles from the codebase rather than inventing parallel mechanisms.
*   Prefer standard browser events (`Ctrl+S`, `Escape`, standard HTML form elements) and single-concern REST endpoints.

### Gate 5: Concrete Specification Quality (Target: 10/10)
*   Deliver exact file diffs and precise implementation details.
*   No marketing buzzwords, speculative abstractions, or self-awarded score matrices.

---

## Pre-Flight Evaluation Command

Before finalizing a plan, run this self-audit:

```
[ ] Scope: Are all features strictly derived from the user request? (Yes = Pass)
[ ] Security: Does the server bind to 127.0.0.1? Are Host and paths validated? (Yes = Pass)
[ ] Testing: Are automated tests running against an isolated sandbox fixture? (Yes = Pass)
[ ] Simplicity: Are we reusing existing codebase patterns? (Yes = Pass)
[ ] Specificity: Are file diffs, endpoints, and commands concrete? (Yes = Pass)
```
If ANY item is "No", revise the plan immediately before presenting to the user.

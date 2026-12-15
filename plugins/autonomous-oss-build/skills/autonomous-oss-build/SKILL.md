---
name: autonomous-oss-build
description: "Orchestrate end-to-end open-source software builds autonomously — research the landscape, design the architecture, debate trade-offs, implement, benchmark, and ship. Use when the user says 'build this OSS for me', 'ship a release-worthy [project]', 'autonomously build [X]', 'plan and build [OSS] end-to-end', 'don't stop till release-ready'. Composes subagent-driven-development, cavecrew, milestone-release, and verification gates into a 4-phase pipeline (Research → Synthesize → Debate → Build+Ship)."
version: 1.0.0
author: Hermes Agent
tags: [autonomous, oss, build, pipeline, research, architecture, release]
category: autonomous-ai-agents
---

# Autonomous OSS Build

End-to-end orchestration pattern for taking an open-source project from idea to release-ready without back-and-forth with the user. Validated on the MRAgent-OSS build (June 2026): arxiv paper → SQLite-backed pluggable memory layer → release pipeline, all driven from a single user prompt.

## When to use

- User says "build this OSS for me" / "ship a release-worthy [project]" / "plan and build [X] autonomously"
- User says "don't stop till it's release-ready" / "keep working till stable"
- User wants the full pipeline: research → design → implement → benchmark → publish

## When NOT to use

- Single-file fix or small feature addition → use `subagent-driven-development` directly
- Repackage / re-ship an existing project → use `milestone-release`
- User wants to direct every step → wrong tool — defer to the user
- The work is purely internal/closed-source → adapt the pattern but skip the release phase

## The 4-Phase Pipeline

```
Phase 1: Research      → 2 parallel subagents (paper/spec + landscape survey)
Phase 2: Synthesize    → main thread writes SPEC.md from the briefs
Phase 3: Debate        → 2 subagents argue opposite architecture positions
Phase 4: Build+Ship    → main thread implements, benchmarks, releases
```

Total subagent budget: ~6-8 dispatches. Total wall time for a 10k-LOC Python package: 4-8 hours.

### Phase 1: Research (2 parallel subagents, ~5-10 min each)

The user's idea is a fuzzy concept. Phase 1 turns it into:
- **A precise algorithm/spec** (from the source paper, if any)
- **A competitive landscape brief** (existing OSS, positioning, anti-patterns)

Dispatch two subagents in parallel in a single `delegate_task` call (using the `tasks=[...]` batch shape). They work on disjoint topics and don't need to coordinate.

**Subagent A — Source-of-truth extractor:**

```
Read the source paper at <URL> and produce a precise algorithm spec I can hand
to a coding agent.

Return:
- Graph schema / data model (exact node types, fields, edge properties)
- Ingestion pipeline (stages, LLM calls, prompt templates)
- Retrieval algorithm (exact pseudocode, stop conditions, where pruning happens)
- Benchmark setup (datasets, eval harness, what the headline metric measures)
- Implementation hints (storage, embeddings, async/sync)
- Reproducibility gaps (what the paper leaves vague)

VERIFICATION: list every URL fetched and what each returned. No fabrication.
```

**Subagent B — OSS landscape surveyor:**

```
Survey existing open-source frameworks in <category> and produce a comparative
brief. For each: positioning, stars/activity, storage, retrieval strategy,
pluggability outside native framework, key weakness.

Then: synthesize "design implications for <our project>" — what gap we fill,
what anti-patterns we must not repeat (cite by name from the landscape).

VERIFICATION: list every URL fetched.
```

Both briefs must end with VERIFICATION gates (see `subagent-driven-development`
skill for the pattern). Without verification, subagents fabricate sources.

### Phase 2: Synthesize (main thread, ~10-15 min)

The main thread writes `SPEC.md` at the repo root. This is **not** delegated — synthesis requires cross-referencing both research briefs, which is exactly what the main thread is best at.

SPEC.md structure:

```markdown
# <Project> — Specification

## 1. Problem & differentiation
[from landscape brief — what gap we fill, what anti-patterns we avoid]

## 2. Algorithm (faithful to <source paper>)
[from source-of-truth brief — schema, pipeline, retrieval loop, with citations]

## 3. OSS design decisions (synthesized from Phase 3 debate)
[from debate briefs — DECIDED choices with rationale]

## 4. Architecture
[file tree]

## 5. Pluggability bar
[what frameworks/agents must work without being installed]

## 6. Anti-patterns to avoid
[from landscape brief — vendor lock-in, op weight, ingest cost, etc.]

## 7. Release criteria
[checklist — what does "release-worthy" mean for this project]

## 8. Out of scope for v0.1
[explicit non-goals]
```

Commit SPEC.md to the new repo before Phase 3 starts. The debate subagents
read SPEC.md as input and either defend or attack it — they don't redo the
research.

### Phase 3: Debate (2 subagents with opposing POSITIONs, ~5-10 min each)

This is the key technique that makes the build autonomous. Without debate,
the main thread guesses at architecture trade-offs and the user has to
correct it later. With debate, two subagents argue from opposing poles,
and the main thread picks the synthesized decision.

Dispatch **two subagents in parallel**, each given an explicit POSITION block:

**Subagent A — Advocate (defends one extreme):**

```
You are the ADVOCATE for <Position X>. Argue for <X> as the v0.1 surface.

Read /root/<repo>/SPEC.md. Your position: <concrete POSITION — e.g. "ONLY a
Python library + CLI. NO MCP, NO adapters, NO benchmarks in main package.">

Build the strongest case you can. Cite specific anti-patterns from the
landscape brief. End with the EXACT minimal v0.1 surface — file tree, public
API, CLI commands, ~3 commands only.
```

**Subagent B — Devil's advocate (defends the opposite extreme):**

```
You are the DEVIL'S ADVOCATE against <Position X>. Argue for <Position Y>.

Read /root/<repo>/SPEC.md. Your position: <opposite — e.g. "Full platform —
library + MCP server + 3 adapters + benchmark harness. Anything less is a
research repo.">

Build the strongest case you can. Cite specific failure modes of "library-only"
OSS releases. End with the EXACT minimal-but-complete v0.1 release — file
tree, every adapter's install path, every benchmark command, verification
steps.
```

**Main thread decides by synthesis.** Don't just take the majority position.
Look for:
- **Points both sides agree on** → high-confidence decisions
- **Strongest counter-argument from the loser** → constraint to honor
- **Specific citations** (anti-patterns, failure modes) → real constraints vs preferences

Write the decision into SPEC.md "§3 OSS design decisions" with a `Choice | Rationale` table. Update §4 Architecture to match.

### Phase 4: Build + Ship (main thread + N subagents, 2-6 hours)

The implementation phase has its own structure. Decompose into atomic commits
(see `subagent-driven-development`'s split-into-single-commit-dispatches pattern).

Recommended subagent dispatch order for a Python OSS package:

1. **Scaffold + core graph + storage** (~30 min, 1 subagent)
   - pyproject.toml, src layout, `core/graph.py`, `core/storage.py`, `__init__.py`
   - Verification: `pip install -e .` + `python -c "from mragent import Memory"`

2. **Ingestion pipeline** (~30 min, 1 subagent)
   - `ingest/{rewriter,embedder,extractor}.py` + prompt templates
   - Verification: ingest a 10-line fixture, check graph populates

3. **Retrieval loop + tools** (~45 min, 1 subagent)
   - `retrieve/{loop,tools,rerank,answer}.py` with verbatim paper prompts
   - Verification: query the fixture from step 2, check evidence is gathered

4. **Adapters + MCP + CLI** (~45 min, 1 subagent — or split if >3 adapters)
   - `adapters/{claude_code,opencode,hermes,langgraph}.py` (each ~50 LOC)
   - `mcp_server.py` with all 7 tools
   - `cli.py` with `mragent init/ingest/query/serve`
   - Verification: `mragent serve --mcp` connects via stdio

5. **Benchmarks + tests** (~45 min, 1 subagent)
   - `bench/{locomo,longmemeval,judge,token_counter}.py`
   - Run on LoCoMo cat-2 (temporal, smallest fixture), verify F1 ≥ paper baseline
   - `tests/` with pytest, ≥80% coverage on `core/`

6. **Release prep** (~30 min, 1 subagent — or main thread)
   - README rewrite (self-host-first, no cloud-first language)
   - LICENSE (MIT), CONTRIBUTING, CHANGELOG
   - GitHub repo via `gh repo create`, push, tag v0.1.0
   - Optional: publish to PyPI via OIDC (see `milestone-release`)

The dispatch order matters. Each step depends on the previous (graph → ingestion → retrieval → adapters → bench → release). Sequential, not parallel. Don't try to compress — the failure modes compound.

## Pitfalls

### Don't run Phase 1 briefs in serial — always parallel

The two research briefs are independent. Serial dispatch doubles wall time for no reason. Use `delegate_task(tasks=[...])` batch shape (max 2 concurrent).

### Don't delegate SPEC.md synthesis to a subagent

Synthesis requires cross-referencing both briefs plus making design trade-offs. The main thread does this best. Subagents working in isolation produce specs that don't reconcile the research.

### Don't skip Phase 3 debate for "obvious" architectures

Every architecture has trade-offs. The debate surfaces them before code lands. Even if you "already know" the answer, the debate briefs become the rationale documentation in SPEC.md §3 — much more honest than the main thread claiming "I considered both sides."

### Don't dispatch debate briefs sequentially

Same as Phase 1 — they're independent. Parallel saves time.

### Don't collapse Phase 4 into one mega-dispatch

A "build the whole thing" brief hits `max_iterations: 50` mid-feature and returns with 60% done. Use the 6-step decomposition above. Each step is ~30-50 calls, finishes reliably, and the parent can verify between steps.

### Don't skip verification between Phase 4 steps

After each step, run the verification command listed in that step's brief. Don't trust the subagent's "DONE" summary. The pattern from `subagent-driven-development` applies: count artifacts on disk, not subagent self-reports.

### Don't auto-publish to PyPI in Phase 4 step 6

If publishing is in scope, use `milestone-release` for the publish step. The OIDC setup, environment configuration, and timing-sensitive merge dance are documented there. Building the package is in scope for Phase 4; publishing it is its own decision.

## Verification at every phase

Every phase ends with a checkpoint the main thread must verify before starting the next phase:

| Phase | Verification |
|---|---|
| 1 | Both subagent briefs returned with VERIFICATION tables. URL counts match brief URLs. No fabrication signals. |
| 2 | SPEC.md exists at repo root, has all 8 sections, commits cleanly. |
| 3 | Both debate briefs returned. Main thread's synthesis is documented in SPEC.md §3. |
| 4 step 1 | `pip install -e .` succeeds. `from <pkg> import <thing>` works. |
| 4 step 2 | Fixture ingest produces expected graph state. |
| 4 step 3 | Fixture query returns evidence + answer. |
| 4 step 4 | `mragent serve --mcp` connects. At least 1 adapter smoke-test passes. |
| 4 step 5 | `pytest tests/` green. Bench harness runs without error on smallest fixture. |
| 4 step 6 | README + LICENSE + CHANGELOG present. GitHub repo exists. Tag pushed. (PyPI optional.) |

If any verification fails, **pause and fix before proceeding**. Don't compound bugs.

## Adaptation patterns

### When there's no source paper

Drop Subagent A from Phase 1. Replace with a focused feasibility / domain-knowledge brief. The user usually has a reference doc of some kind — API docs, competitor source code, RFC. Extract from that instead.

### When the landscape is well-known to the user

Drop Subagent B from Phase 1. Skip to Phase 2 with just the algorithm spec + your own knowledge of competitors. Update SPEC.md §6 anti-patterns from memory, but be explicit in SPEC.md that the landscape brief was skipped.

### When the user has strong opinions on architecture

Skip Phase 3 entirely. The debate is most valuable when there's genuine uncertainty. If the user said "I want X, Y, Z" explicitly, just write SPEC.md §3 with their choices. Don't waste tokens on a debate they'll ignore.

### When the project is small (< 2k LOC, single-file)

Collapse Phase 4 into 2-3 dispatches instead of 6. The decomposition overhead is not worth it for small projects.

### When the project is large (> 20k LOC, multi-package)

Add a Phase 4.5: integration review (see `subagent-driven-development` Step 3). The integration review catches inconsistencies the per-step subagents miss.

## Support files

- `references/pipeline-example-mragent.md`: Worked example of the full 4-phase pipeline on the MRAgent-OSS build (arxiv paper → SQLite-backed memory layer → release), including all subagent briefs verbatim, the synthesis SPEC.md, the debate synthesis, and the per-phase verification commands.

## Related skills

- `subagent-driven-development` — per-task implementation + 2-stage review
- `cavecrew` — parallel debate (lighter-weight alternative for AFK decisions)
- `milestone-release` — Phase 4 step 6 ship mechanics (OIDC, PyPI, GitHub Release)
- `writing-plans` — plan structure for the per-step briefs
- `spec-writer` — alternative SPEC.md authoring workflow if Phase 2 is heavier than usual
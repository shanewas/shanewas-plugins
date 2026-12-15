---
name: terse-review
description: Use when reviewing a diff, branch, file, or directory and you want terse one-line findings grouped by severity with a confidence floor of 80. Triggers on "/terse-review", "review this code", "audit this file", "review the diff", "code review", or any request to review code.
allowed-tools: Bash, Read, Grep, Glob, Agent, Write
---

# Terse Review

Multi-lens parallel code review. Terse output. Confidence floor 80.

## When to use

- User invokes `/terse-review`
- User asks "review my code", "audit this file", "review the diff", "check this PR"
- Pre-merge sanity check on unstaged or branch changes
- Reviewing a single suspicious file or function

## When NOT to use

- Mid-implementation while writing code (use verification-before-completion instead)
- Pure exploration with no intent to find defects
- Single-line typo (just fix it)
- Wanting prose narrative review (use pr-review-toolkit agents directly)
- Linter-style style checks (use ruff/eslint/golangci-lint)

## Flow

1. **Determine scope**
   - Default: `git diff --name-only origin/main...HEAD` (fall back to `git diff --name-only HEAD` if no main)
   - User override: `/terse-review src/foo.py` → scope = that path
   - If no git repo: scope = current directory

2. **Load knowledge base** (priority: later overrides earlier)
   - `checklist.md` (default curated rules, always)
   - `./.review-rules.yaml` (project custom rules, if exists)
   - `./CLAUDE.md` / `./AGENTS.md` (project conventions, if exists)
   - `~/.claude/CLAUDE.md` (user global, if exists)
   - `graphify-out/graph.json` (project knowledge graph, if exists)

3. **Fan out 7 parallel lens subagents** — `general-purpose`, each gets:
   - Scope (list of files)
   - KB context (concatenated relevant rules)
   - Lens prompt (`lenses/<lens>.md`)
   - Output path: `graphify-out/review/.lens_<name>_<ts>.json`

   The **no-regression** lens is the one lens scoped to a diff rather than to files: it reads changed hunks and then searches *outside* scope for callers. On a scope with no diff (a directory or single-file audit with a clean tree) it returns empty — skip it there rather than fanning it out.

4. **Merge + dedupe + filter** (in main thread, after all 7 return)
   - Dedupe key: `(path, line, first-50-chars-of-problem)`
   - Sort: severity desc (bug → risk → nit → q), then confidence desc
   - Filter: drop confidence < 80 (unless 🔵 nit, which always passes)

5. **Render terse**
   - Format: `path:line: 🔴|🟡|🔵|❓ bug|risk|nit|q: <problem>. <fix>.`
   - Top: `Review: N findings (X 🔴, Y 🟡, Z 🔵, W ❓). Confidence floor 80.`
   - Bottom: count summary + optional KB notes

6. **Cleanup** — delete `graphify-out/review/.lens_*.json` after render

## Output format

```
Review: 7 findings (2 🔴 bug, 3 🟡 risk, 2 🔵 nit, 0 ❓). Confidence floor 80.

src/auth.py:42: 🔴 bug: user can be null after .find(). Add guard before .email.
src/api/queue.ts:23: 🟡 risk: no retry on 429. Wrap in withBackoff(3).
src/api/queue.ts:88-140: 🔵 nit: 50-line fn does 4 things. Extract validate/normalize/persist.
src/types/user.ts:12: 🟡 risk: optional `email?` then .toLowerCase() — NPE. Use ?? '' first.
src/db/queries.ts:67: 🔴 bug: N+1 query in loop. Use IN-clause batch.
src/comments/parser.py:55: ❓ q: comment says "handles edge case" — which edge case?
src/main.ts:200: 🔵 nit: `data` shadows outer `data` in nested scope. Rename inner.
```

## Severity rules

- **🔴 bug** — broken behavior, will cause incident. Confidence 90-100.
- **🟡 risk** — works but fragile. Race, swallowed error, N+1, missing null guard. Confidence 80-89.
- **🔵 nit** — style, naming, micro-optim. Author can ignore. Any confidence.
- **❓ q** — genuine question about intent. The reviewer is uncertain, not suggesting.

Structural gates (`checklist.md` G*) are the one category that judges the diff rather than the code: a file crossing 1000 lines, a special-case branch bolted into an unrelated flow, or a refactor that relocates complexity without deleting any. They emit 🟡 risk at confidence 90 and survive the filter by design — waivable with a stated reason, never silently dropped.

## Drop

- "I noticed...", "It seems like...", "You might want..."
- "This is just a suggestion but..." — use `nit:` instead
- Restating what the line does — reviewer can read the diff
- Praise mid-finding — say it once at the top
- Hedging ("perhaps", "maybe", "I think") — if unsure use `q:`

## Keep

- Exact `path:line` (or `path:line-line` for ranges)
- Exact symbol/function/variable names in backticks
- Concrete fix, not "consider refactoring this"
- The *why* if the fix is non-obvious from the problem statement

## KB-aware behavior

- **CLAUDE.md / AGENTS.md**: scan for MUST/MUST NOT/NEVER/DO NOT patterns. Match against reviewed code. Each match = 🔴 bug (confidence 95).
- **.review-rules.yaml**: schema `{name, severity, pattern, message, paths?}`. Simple regex match per file. Match = emit per rule severity.
- **graph.json**: load with NetworkX. For each reviewed file's nodes, surface their `INFERRED` edges as 🟡 risk context. Do NOT auto-flag as bug — verification needed.
- **checklist.md**: 40+ curated items grouped by category. Each lens prompt includes relevant checklist subset.

## Boundaries

- **Reviews only** — never writes the fix, never modifies files
- **Confidence filter** — drops <80 (except 🔵 nits)
- **No linter integration** — use ruff/eslint/golangci-lint separately
- **No test runner** — `test-coverage` lens reads test files but does not run them
- **"stop terse-review" or "normal mode"** — switch to verbose narrative review

## Files in this skill

| File | Purpose |
|---|---|
| `SKILL.md` | This file — meta + flow |
| `checklist.md` | Default curated bug/risk rules |
| `lenses/bugs.md` | Bugs lens subagent prompt |
| `lenses/no-regression.md` | Blast-radius lens prompt — callers of changed code |
| `lenses/silent-failures.md` | Error-handling lens prompt |
| `lenses/simplify.md` | Simplification lens prompt |
| `lenses/type-design.md` | Type-design lens prompt |
| `lenses/comments.md` | Comment-quality lens prompt |
| `lenses/test-coverage.md` | Test-coverage lens prompt |
| `examples/bug.md` | Sample 🔴 output |
| `examples/risk.md` | Sample 🟡 output |
| `examples/nit.md` | Sample 🔵 output |
| `README.md` | Quick invocation reference |

## Scope-empty behavior

If scope resolves to zero files (e.g. `git diff` empty):
```
Review: scope empty. Nothing to review.
```
No fan-out. No KB load. Exit.

## Failure modes

- **Lens agent returns no JSON file**: warn `"<lens> lens missing from disk"`, skip that lens
- **More than half lenses fail**: stop, tell user to re-run with verbose mode
- **Scope contains non-code files only** (e.g. only .md): proceed but most lenses will find nothing — output is mostly empty
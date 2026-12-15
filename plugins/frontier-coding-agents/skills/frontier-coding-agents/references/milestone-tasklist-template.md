# Milestone Task List Template

Use this structure when creating `.hermes/<version>-tasklist.md` for multi-release roadmaps.

```markdown
# <version>: <title>

## Context
Repo at `/path/to/repo`, current tag <tag>.
All changes are in this repo. DO NOT commit, push, or create PRs.

## Tasks

### P<N>: <Phase Title>
1. **Task description** — Details
2. **Task description** — Details

### P<N>: <Phase Title>
3. **Task description** — Details

## Files to touch
- path/to/file.py (reason)
- path/to/file.py (reason)

## Dont
- Don't commit, push, or create PRs
- Don't modify workflow YAMLs or recorder code
- Don't change existing passing tests
```

## Key Rules
1. Store at `.hermes/<version>-tasklist.md` — not in the repo root
2. Include a "Dont" section — OpenCode is over-eager with git operations
3. Use numbered tasks (1, 2, 3…) not bullets — easier to reference in status updates
4. List files to touch explicitly — prevents OpenCode from scanning unnecessary areas
5. Keep success criteria minimal but testable
6. Use `--file .hermes/<tasklist>.md` when delegating to OpenCode

## Batched Multi-Milestone Group Pattern

For a "take it all the way to vX.0.0" request spanning multiple milestones:

**Instead of** one task file per version (10 files, 10 OpenCode runs),
**Do** one task file per logical group (3-4 files, 3-4 runs).

### Grouping Strategy
| Group | Milestones | Rationale |
|-------|-----------|-----------|
| A | Workflow intelligence + Orchestration | Both touch workflow/player/schema modules |
| B | Security + Scale + SDK | Infrastructure and API layer |
| C | Browser expansion + Adaptive + Migration + GA | Final stretch, all touch different modules |

### Per-Group Task List Structure
```markdown
# Group A: v1.2.0 + v1.3.0 — Workflow Intelligence + Orchestration

## v1.2.0 — Milestone Title
Files: workflows/player.py, workflows/recorder.py, workflows/schema.py, tests/

### P1: Feature name
- Task description with exact method names and expected behavior

### P2: Feature name
- Task description

## v1.3.0 — Milestone Title
New module: production/workflow_orchestrator.py

### P1: Feature name
- Task description

### Tests
- Unit tests for all new modules
- Tests for [specific behavior]

## Dont
- Don't commit, push, or create PRs
- Don't modify [unrelated module]
```

### Per-Group Lifecycle
1. Create task list → delegate to OpenCode with `--file` + `--variant high` + `timeout=600`
2. After OpenCode completes/times out: compile-check, test, fix failures directly
3. Commit ALL changes in one commit referencing ALL milestone versions
4. Tag each version separately (`git tag -a v1.2.0 && git tag -a v1.3.0`)

# Spec Review Template

A standardized template for reviewing technical specifications against an existing codebase before implementation begins.

## When to Use

Use after writing specs for an existing project — before any implementation starts. This catches:
- Mismatches between spec data models and existing DB schemas
- Duplicate/conflicting localStorage keys or state shapes
- Assumptions that violate existing architectural patterns
- Interfaces that diverge from existing Zod/Drizzle/Fastify conventions
- Spec-defined tables that already exist under a different name

## Review Sections

### CRITICAL FIXES 🔴
Must-fix issues that would break functionality or data integrity if implemented. Each item:
- **ID**: e.g., `C01`
- **Location**: Spec section vs actual file path
- **Issue**: Root cause description
- **Fix**: Precise change needed (include code snippets if applicable)

### MAJOR FIXES 🟡
Should-fix issues before implementation begins. Same structure as critical.

### MINOR FIXES / NOTES 🟢
Nitpicks, documentation notes, deferred improvements.

### SPEC STRENGTHS ✅
What the spec got right — important for positive reinforcement and avoiding over-correction.

### CHECKLIST
Before any implementation begins:
- [ ] All critical fixes resolved
- [ ] All major fixes resolved or documented as accepted risk
- [ ] Spec aligns with existing DB schema conventions
- [ ] Spec aligns with existing API patterns
- [ ] Spec reuses existing localStorage keys / state shapes where applicable
- [ ] No new tables proposed when existing ones can be extended
- [ ] Timestamps/defaults match existing Drizzle/ORM pattern (DB-side vs app-layer)

### MINIMUM VIABLE START 🏃
The single highest-impact fix that can be done in <30 minutes, separate from the full roadmap.

## Example Output Structure

```markdown
## 🔴 CRITICAL FIXES

### C01: [Issue Name]
**Location:** Phase X spec §4.2 vs `actual/file/path.ts`
**Issue:** The spec defines `KanaProgress` as `{currentDay, days, ...}` but the component
  uses `{hiraganaDay, katakanaDay, ...}`. Two parallel localStorage keys exist.
**Fix:** Remove duplicate localStorage logic from `KanaCourse.tsx`, import the shared
  `useKanaProgress` hook, align interfaces.

## 🟡 MAJOR FIXES
...

## ✅ SPEC STRENGTHS
- Phase spec correctly preserves existing 5-phase day flow
- Edge case tables are comprehensive and testable

## 🏃 MINIMUM VIABLE START
Fix C01: unify `KanaCourse.tsx` data layer with `useKanaProgress.ts` (~30 min).
```

## Workflow Integration

This review should be a **standard gate** between spec completion and implementation start. It takes 15-30 minutes and prevents days of rework caused by spec-codebase drift.

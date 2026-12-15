---
name: claim-verification
description: "Verify factual claims before stating them — job status, server state, tool results. Auto-triggers on checkable claims."
---

# Claim Verification Skill

## Purpose

Catch and suppress hallucinations before they reach the user. Every factual claim must be verified against a source.

## Workflow

### Before making ANY factual claim:

**Step 1: Call `check_claim`**

```
Tool: check_claim
Args:
  claim: "the specific claim you're about to make"
  context: "where this claim came from (email, memory, tool output)"
```

**Step 2: Interpret result**

| Status | Confidence | Action |
|--------|-----------|--------|
| VERIFIED | 1.0 | State as fact, cite the source |
| INFERRED | 0.4–0.9 | State as "inferred", tag with uncertainty |
| UNVERIFIED | 0.0 | **Suppress** or say "I don't know" |

**Step 3: After response, call `audit_response`**

```
Tool: audit_response
Args:
  response: "your full response text"
  response_type: "job_claim" | "server_state" | "technical" | "planning" | "general"
```

If `passed: false` and `high_risk_count > 0`: revise the response before sending.

---

## Trigger Conditions (always verify these)

### Job Claims
- "Mico rejected me"
- "Julie sent the result"
- "ExaWizards reapply in July"
- "DeNA is blocked until June"
- Any salary/numbers from emails

### Server/System Claims
- "Docker is running"
- "cron is healthy"
- "MCP server is up"
- "Oracle is offline"
- "disk is at X%"
- Any server state assertions

### Configuration/Architecture Claims
- "skill_wrapper auto-logs"
- "morning-kickoff runs at 7am"
- "there are 8 enabled crons"
- Any claim about system config

### Date/Time Claims
- "interview was Tuesday"
- "email was sent today"
- "cron hasn't run in 3 days"
- Any date-related claim without checking

### Number Claims
- "queue has 5 items"
- "17 entries in agent_runs"
- "disk at 58%"
- Any specific number about system state

---

## Integration

Call `check_claim` and `audit_response` via the multi_task MCP tool or directly — both are registered as MCP tools in the `multi_task` server.

All verification results are logged to `memory/hallucination_log.jsonl` for pattern analysis.

---

## Suppression Rules

**SUPPRESS and replace with "I don't know" when:**
- `check_claim` returns UNVERIFIED + confidence 0.0
- The claim is a specific number, date, or state
- No tool output, email, or memory entry confirms it

**SUPPRESS the specific claim, keep the rest when:**
- Only part of the response contains UNVERIFIED claims
- e.g., keep "disk space is healthy" but remove "at 58%"

**Always add uncertainty suffix when INFERRED:**
- "→ inferred, may need verification"
- "→ based on last check, confirm with status_check.py"

---

## Response Types for audit_response

| Type | When to use |
|------|-------------|
| `job_claim` | Claims about job status, recruiter emails, interview results |
| `server_state` | Claims about Docker, cron, server, disk, memory |
| `technical` | Claims about architecture, MCP setup, skill config |
| `planning` | Plans with numbered steps, action sequences |
| `general` | Everything else |

---
name: post-fix-adversarial-verification
description: "After shipping a code fix, re-verify the fix itself by proving the edit landed, sweeping sibling paths for the old behaviour and executing the real code path, so an incomplete or unlanded fix is caught by the next check instead of reaching users."
---

# Post-Fix Adversarial Verification

## Prove the edit landed before reporting it

- Check the shipped tree and the commit history for every edit a report claims, and treat a claim with no matching change in the tree as not shipped.

- Re-run the check after any chained shell command, script or delegated edit, because a chain that short circuits can leave the edit unapplied while the surrounding steps succeed.

- State plainly in the report when a claimed edit did not land, land it, and verify it in the tree and again on the live surface before calling it fixed.

## Sweep the sibling paths

- List every path that shares the fixed code, data shape or rule, such as the other session builders, the other surfaces that read the same measure, and the other entry points into the same state.

- Check each sibling for the old behaviour after the main path passes, because a fix that lands on one path while a sibling keeps the old behaviour is the most common way a fix stays incomplete.

- Fix a sibling that still shows the old behaviour in the same batch, and record a sibling that is intentionally different as a design decision instead of patching it silently.

## Execute the real path, not the text

- Drive the real renderer, builder or handler the fix touched with realistic inputs, and fail the check on any throw, rather than searching the source for expected strings.

- Trace the scope and the call path of new or changed code, because a check that reads the text cannot see a variable used outside its scope or a rule in the picking machinery that silently excludes every candidate.

- Add a semantic check where a value is graded, matched or displayed against a key, so the explanation, label or answer is verified against its own key and not a neighbouring one.

## Report the verification result separately

- Report the verification of the previous batch as its own result with its counts, naming each defect it found in the earlier fix before describing new work.

- Keep a verification method that catches a defect as a standing step for later batches, the way a history check stays after it proves a claimed edit never landed.

- Ship nothing extra when the verification finds nothing over the bar, and say so, rather than inventing changes to fill the batch.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Re-verify a random sample of older claimed fixes alongside the latest batch when time allows, because an unlanded or partial edit can stay live for many cycles before a user visible path reaches it.

- Prefer one adversarial pass written against the failure shapes already seen in the project over a larger generic test expansion, because the recurring shapes are where the next defect most likely sits.

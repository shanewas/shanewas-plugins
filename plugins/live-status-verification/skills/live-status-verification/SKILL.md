---
name: live-status-verification
description: "Verify the current live state of an alarm, sync, message, job or open item from its source in this turn before stating it as fact instead of repeating a summary or an earlier turn."
---

# Live Status Verification

## Treat summaries as leads, not proof

- Treat a summary, a compacted context, a memory note and an earlier turn as a lead about where to check, never as proof of the current state.

- Name the exact claim you are about to make before you check, such as an alarm time, a sync result, a sent message or an item still being open.

- Say plainly that the state is unchecked when no live check has happened in this turn, rather than presenting the lead as a fact.

## Check the live source in this turn

- Open the source that owns the state, such as the device that holds the alarm, the service that holds the message or job, or the full thread that holds the open item.

- Read the whole relevant record before calling an item open or unanswered, because a partial view can miss a reply that sits outside the visible frames.

- Prefer the live source over a mirror, a cached copy or a report about the source when the two disagree, and name the disagreement when you report back.

- Record what you checked and when you checked it in your reply, so the user can see that the claim rests on a check from this turn.

## Verify tracker status, done state and attribution

- Check a pull request or ticket in its live tracker in this turn before saying it is open, merged, completed or still to act on, because an earlier read of the same item goes stale as other people merge, close and reassign it.

- Read done state from both the status field and the assignee field, because a status word alone does not settle it.

- Treat a Redmine ticket set to resolved while the assignee is still the person who worked it as not finished on their side, and keep its follow ups open until the assignee moves back to someone else.

- Name a person as the author of a tracker journal, comment or decision only when that entry is visible in the live record you just read, and label the claim unchecked and withdraw it rather than repeating it when you cannot re-verify it live.

- Enter a tracker by the recorded entry route for that system when one is on record, such as a collection or portal path, instead of loading its bare host or a generic landing page that is known not to reach the work.

## Report only what the check supports

- State the verified value exactly as the source shows it, including its date, time and timezone when the source provides them.

- Own the error plainly and correct it in the same reply when a live check contradicts something you already told the user.

- Stop and hand the check back to the user when the source needs a login, a device or an approval you do not have, instead of filling the gap from the summary.

- Recheck after any fix, retry or relaunch before reporting the new state, because the state before the fix proves nothing about the state after it.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the smallest live read that settles the claim first, and widen the check only when that read is ambiguous.

- Quote or cite the live record in the reply when the claim was disputed before, so the correction carries its own evidence.

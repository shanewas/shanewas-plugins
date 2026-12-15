---
name: blocked-session-instruction-recovery
description: "Recover every user instruction dropped during a platform block or nonsense refusal episode by inventorying, verifying and resuming each one when the session returns, so the user never has to repeat work."
---

# Blocked Session Instruction Recovery

## Recognise the blocked episode

- Treat a run of nonsense refusals, abrupt non answers or replies unrelated to the request as a possible platform block, not as completed work.

- Record the start and end of the episode from message timestamps when they are available, and say plainly that the cause is unverified when no root cause has been established.

- Stop claiming any instruction from inside the episode was done, sent or started until a live source or the work itself proves it.

## Inventory every dropped instruction

- Re-read the full conversation across the episode window and list each user instruction in order, including short follow ups that changed or cancelled an earlier instruction.

- Mark each item as not started, partly done, done and verified, or superseded by a later instruction from the user.

- Check side effects before resuming, such as a rule already created, a draft already posted or a task already running, so recovery does not duplicate work the blocked session somehow completed.

## Resume without making the user repeat

- Resume each not started and partly done item in the order the user gave it, starting with any item carrying a deadline or someone waiting.

- Ask the user only about an item whose intent is genuinely ambiguous after the full thread is read, and present that one decision on its own with a recommendation first.

- Report the recovery as a short list naming each instruction and its resumed state, so the user can see at a glance that nothing was silently lost.

## Close the episode

- Verify each resumed item on its live surface before calling the recovery complete, and split verified results from agent reported results.

- Note the episode and its dropped items in the shared record for the day, so another chat picking up the same work does not assume the blocked session handled it.

- Keep the inventory until every item is verified or superseded, and surface any item still open at the next status update instead of letting it age silently.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Rebuild the inventory from the raw thread rather than a chat summary when the two disagree, because summaries written during a block can carry the same dropped items forward as if they were handled.

- Recover one chat at a time when a block spanned several chats, because an instruction resumed in the wrong chat creates the duplicate work this method exists to prevent.

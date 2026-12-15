---
name: separated-content-memory-gate
description: "Keep content from chats or topics the user has designated as separate out of central memory, daily logs, synced vaults, briefings and follow-ups by checking the source before any memory write or summary."
---

# Separated Content Memory Gate

## Check the source before any memory write

- Identify the chat and topic a fact came from before you write it to central memory, a daily log, a vault or any synced mirror.

- Stop the write when the source is a chat or topic the user has designated as separate, even when the fact itself looks useful or durable.

- Apply the same stop to briefings, summaries, roundups and follow-ups, so separated content never reaches the user again through a later surface.

- Treat a synced mirror as a second write, not a copy, and check separation again before anything is mirrored or pushed.

## Handle material already written

- Report what was written, where it landed and which copies or mirrors carry it, before you delete or edit anything.

- Follow the user's decision on the existing copies exactly, including a decision to leave lines in place and seal the topic going forward.

- Never reopen, quote or summarise the separated material while reporting the leak or confirming the fix.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Keep a short standing list of the chats and topics the user has designated as separate in the routing notes the memory writer already reads, so the check takes seconds.

- Run the separation check as part of the nightly log and sync routine, before the sync starts, rather than scanning for leaks after a push.

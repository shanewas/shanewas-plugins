---
name: scanner-safe-secret-examples
description: "Write test fixtures, notes and documentation about tokens and passwords in shapes that secret scanners cannot mistake for real credentials, so pushes and memory syncs are not blocked by fake examples."
---

# Scanner-Safe Secret Examples

## Shape the fake value so it cannot parse as a credential

- Build every fake token, key and password so its structure breaks the real format, for example by using a wrong length, a missing required prefix segment, or plain words in place of the encoded body.

- Avoid the real prefix plus a plausible body pattern, even with filler characters, because scanners match on shape rather than on whether the value works.

- Never split a realistic value across concatenated string literals or variables to hide it, because scanners join concatenated literals before matching and the push is still rejected.

- Keep the fake value obviously fake to a human reader as well, so a later reader does not treat it as a leaked real credential and start a rotation or scrub effort.

## Write about credential patterns without reproducing them

- Describe a pattern in words when a note, daily log or doc only needs to record that a pattern exists, such as saying a connection string carried a password field instead of pasting the field and a sample value.

- Redact sample values in quoted config, logs and code snippets down to the field name before the text lands in a repo, a synced memory file or a test fixture.

- Use the safe marker a repo already supports only for a line you have read and confirmed holds no real credential, and never use a marker to wave through a value you have not inspected.

- Treat a scanner block on a literal pattern mention as a signal to rewrite the mention, not as proof a real secret leaked, and say which of the two it was when you report the block.

## Place the safe marker where the blocking scanner reads it

- Check the line endings of a flagged file before placing a safe marker, because a marker that looks correct in an editor can sit on a different line to the scanner.

- Place the marker before the carriage return on a flagged line in a CRLF file, so the marker and the flagged value stay on the same line when a scanner splits lines on the carriage return alone.

- Remember that different scanners split lines and join text differently, so a marker placed for one scanner does not automatically cover a flagged line for another scanner.

- Treat a pass from a different checker as a lead only, because a shell checker can pass a file that the scanner which actually blocks the push or sync still flags.

- Verify a marker fix with the actual blocking scanner or the actual sync it blocked, and confirm the run completes instead of assuming the new placement passed.

- Run that actual check a second time when the block had already recurred across earlier runs, and report the fix as done only after the repeat run is also clean.

## Check before the push or sync

- Scan new fixtures, notes and docs for credential shaped strings before committing, using the scanner or push protection the repo already has where one is available.

- Search the staged diff for real prefixes, password field assignments and token shaped runs, and rewrite any hit into a structurally fake shape before pushing.

- Verify the retry after a rewrite by confirming the push or sync completed, not by assuming the new shape passed.

- Record the lesson beside the work that produced the fixture or note when a scanner blocks a push, so the next batch in the same project starts from the safe shapes.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate fake values from a template with a fixed broken shape shared by the whole test suite, instead of inventing a new fake value per test.

- Keep one short list of approved safe shapes for each credential type a project tests, and reuse it in fixtures, docs and notes.

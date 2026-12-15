---
name: portal-submission-handoff
description: "Complete a government or institutional web portal submission that may fail silently, by inventorying every field, verifying whether anything was recorded, and handing the final click to the user when a native dialog blocks automation."
---

# Portal Submission Handoff

## Inventory before filling

- Inventory every required field before entering anything, including conditionally required blocks that only appear after another field is set, and pull each value from its source document instead of asking the user for facts already in records.

- Check whether the portal offers any draft save before you start, and treat a portal with no draft save as a single session that can expire and lose the whole form.

- Save a refill record outside the portal as you fill, holding every field value, every attachment choice and every decision made, so an expired session can be refilled from the record instead of from memory.

- Decide the open choices one at a time with the user before filling, and write each settled choice into the refill record as soon as it is picked.

## Verify attachments and computed values

- Verify each attachment sits in the slot the portal intends for it, not only that the right number of rows is filled, and recheck the slots after any refill.

- Treat a computed fee or total that looks wrong as a portal fault signal, and recheck which field combination drives the calculation before accepting the figure.

- Treat a preview that shows a field blank after you entered and re-entered the same value the same way as a portal fault, and record that in the refill record instead of changing correct data to chase it.

## Submit and prove it landed

- Expect some portals to fail silently on submit, with no error shown and nothing recorded, and never report a submission as done from the click alone.

- Verify every submit by searching the portal for the resulting application or record afterwards, and state plainly that nothing was recorded and nothing was paid when the search finds nothing.

- Stop after a small number of identical silent failures instead of retrying the same click, because repeated automated submits did not change the outcome in the observed cases.

- Suspect a native browser dialog when a submit registers but nothing happens, because automation cannot see or confirm that dialog and the click looks like a total failure.

- Hand the final submit click to the user when a native dialog is the blocker, and ask them to screenshot any popup the portal shows so you can read it and guide the next step.

## Report the state honestly

- Split the report into what you verified yourself, such as a search showing no record, and what is still waiting on the user, such as the final click only they can make.

- Leave the filled form open and untouched when the submission is waiting on the user, and say exactly which single action remains.

- Update the refill record with the final state before ending, including the verified fee breakdown and the attachment slots, so the next session starts from the record.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Fill the form in the user own browser session when the portal is known to use native dialogs, so the handoff click needs no session transfer.

- Complete the inventory and the refill record in an earlier sitting when the portal has no draft save, so the live session is spent only on entry and submission.

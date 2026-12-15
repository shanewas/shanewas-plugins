---
name: outgoing-draft-pre-send-gate
description: "Gate private Messenger, mail and chat drafts through send authorization, fact, attribution and anti-slop checks before they are sent or shown as ready."
---

# Outgoing Draft Pre-Send Gate

## Confirm the send is actually instructed

- Classify the user utterance before drafting anything, and treat a statement in report form about a send the user already made as a report, not as an instruction to send it again.

- Stop and confirm before any send or post when the wording can read either as a report of the user own action or as an instruction to you, and proceed only on an explicit yes that names the send.

- Check the target thread before posting for the same content already posted by the user, and do not post a duplicate when that check finds it there.

- Treat an explicit send instruction for a named draft as the authorization for that draft only, and return to confirmation for any new recipient, thread or changed text.

## Scope the draft

- Apply this gate to private drafts only, such as a Messenger message, a mail draft or a chat post written for one person or a known group.

- Send public posts and public replies to the public writing skill first and do not treat this gate as a substitute for it.

- Run every check below before the draft is sent or presented as ready to send.

## Gate every private draft

- Write the draft to a scratch file before it leaves.

- Run `python3 ~/workspace/custom-skills/anti-slop/scripts/detect_slop.py --json <file>` on that file and revise until it reports no substantive finding.

- Hold the draft and label it unchecked when the detector cannot run, rather than sending it on trust.

- Delete the scratch file once the draft has been checked and handed over.

## Check facts and attribution before tone

- Verify every factual claim in the draft against its source, including who said, saw or did each thing the draft reports.

- Fix a factual or attribution error before polishing wording, because a clean style check cannot repair a wrong claim.

- Drop any claim you cannot verify from the source instead of softening it into the draft.

## Match the recipient register

- Match the register the user already uses with that recipient, such as plain factual wording for a factual update, rather than an essay style.

- Treat a clean detector score as a lint result only and rework the draft when the user says the tone is wrong for that recipient.

- Shorten the draft when it reads composed, because a shorter plain version usually carries the point without the wrong register.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user for their rough lines and edit those lightly when the draft keeps landing in the wrong register.

- Split a long update into a short factual message now and detail later when the full version keeps failing the checks.

- Hold the draft for the user to read when a fact or the right tone stays uncertain after one revision pass.

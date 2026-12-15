---
name: store-account-preflight
description: "Verify the signed in store account and publisher match the account designated for a release before any enrollment, creation or upload in a developer store console."
---

# Store Account Preflight

## Verify the account before touching the console

- Read the account the user designated for this release from their instructions or standing notes before you open the store console.

- Check the signed in account shown in the console against that designated account and stop cold when they differ, without creating, enrolling or uploading anything.

- Confirm the publisher name shown in the console matches the publisher the user expects for this release.

- Confirm one item the user already owns under that publisher is visible in the listing view, such as a published add-on or app, before you proceed.

## Handle saved logins carefully

- Check that a saved login for the designated account exists as its own entry before you rely on it, because saving one address can overwrite an entry for another account.

- Hand the sign in step back to the user when the only saved login belongs to a different account, rather than signing in with the wrong one.

- Report which account and publisher you verified, and what you could see under them, before you start the release steps.

## Proceed only on a match

- Begin enrollment, creation or upload only after the account, the publisher and the expected existing item all match.

- Recheck the signed in account after any sign in, account switch or authenticator approval, because a session can land on a different account than the one intended.

- Verify the live listing after publishing and report the store, the version and the publisher it appears under.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to confirm the designated account in the release request itself when their notes name more than one account for the same store.

- Do a read only listing check on a separate day before a planned release when the account state is uncertain, so a mismatch does not block the release session.

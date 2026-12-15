---
name: transaction-nature-provenance
description: "Trace a bank credit, tracker column or other money record to its source before naming it income, a refund, a transfer, a loan or a cost, and keep it unknown until the source settles it."
---

# Transaction Nature Provenance

## Treat a stored label as a lead, not proof

- Treat a tracker column heading, a category name and a summary label as a lead about where to check, never as proof of what the money is.

- Name the exact claim before you make it, such as income, earnings, a refund, a reimbursement, a transfer, a loan, a cost reversal or unknown.

- Say what record would settle the nature while it is unsettled, instead of filling the gap with the stored label.

## Trace the money to its source

- Open the source record that created the entry, such as the bank statement line, payslip, invoice or transfer record, and read the payer, direction, date and amount from that record.

- Match a credit against the outflow it may repay, such as an earlier payment, a payroll deduction or a claim, because a return of money already spent is not new income.

- Check cadence, skipped months and amount variation against the claimed nature, and treat a pattern that fits a refund or reimbursement as a reason to verify rather than a reason to relabel on a guess.

- Ask the user what the payment is when the source record does not settle it, and record their answer as their identification rather than as a verified fact until a document confirms it.

## Use only the traced nature downstream

- Feed tax, eligibility, budget and affordability calculations only with amounts whose nature you have traced, and show any unidentified amount separately with its effect left open.

- Never call unidentified money income, earnings or side income in chat, advice or a maintained record, because that label can carry tax, employment and immigration consequences beyond the arithmetic.

- State the payer and source document beside any nature claim that another calculation depends on, so a later session can recheck the claim instead of repeating the label.

## Fix the source record, not only the reply

- Correct the heading or category in the maintained tracker once the trace settles the nature, preserving the amounts and adding a short provenance note that names the payer and source.

- Rename an unsettled column to an unidentified label rather than leaving an income heading in place, and re-read the record after the edit to confirm the new label and totals.

- Search the records you maintain for the same wrong label after a correction, and fix each copy so the next summary cannot repeat it.

- Own the error plainly when the user disputes a label, stop defending the heading, and trace the source before offering any new name for the money.

## Available connectors

- [Google Sheets](/opt/hatch/connectors/google_sheets/CONNECTOR.md) for reading and correcting a maintained finance tracker and its column labels.

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for finding the statement, payslip or other source document behind an entry.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

### When available

- These connectors depend on the user's channel or devices. `muse.connector_search` shows which ones this session has.

- [Money Forward ME](/opt/hatch/connectors/moneyforward_me/CONNECTOR.md) for balances, transactions and household spending by category.

## Alternatives for better results

- Reconcile a full statement period line by line when one unidentified series appears, because sibling entries often share the same payer and settle the pattern at once.

- Present a calculation with and without an unidentified amount when a decision cannot wait for the trace, and label both results as conditional.

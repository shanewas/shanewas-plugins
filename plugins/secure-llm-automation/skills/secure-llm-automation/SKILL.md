---
name: secure-llm-automation
description: "Patterns for LLM automation processing untrusted input with prompt injection resistance."
version: 1.0.0
author: Nova
tags: [security, llm, automation, prompt-injection, structured-output]
---

# Secure LLM Automation

This skill captures the preferred architecture for building automation that feeds untrusted data into LLMs.

## Core Principles

1. **Never trust input** — Always sanitize before LLM.
2. **Structured output only** — Force JSON schema, never free-form.
3. **Defense in depth** — Rule-based pre-filters + LLM guards + output validation.
4. **No autonomous actions** on high-risk or injected content.

## Recommended Pipeline

1. Input sanitization (HTML stripping, control char removal, known injection phrase redaction)
2. Deterministic rule-based pre-filter (suspicious patterns, long base64, repeated instructions)
3. Strict JSON schema enforcement in prompt
4. Post-processing validation of LLM output
5. Risk flagging (`risk_level`, `injection_detected`)

## When to Apply

- Email analysis
- Webhook processing
- User-generated content
- Any external data fed to LLM

## Anti-Patterns to Avoid

- Raw prompt + free text output
- Direct execution of LLM-suggested actions without confirmation
- Skipping sanitization for "internal" sources

This pattern was established during the Gmail intelligent processor implementation.
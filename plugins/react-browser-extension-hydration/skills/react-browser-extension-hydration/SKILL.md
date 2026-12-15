---
name: react-browser-extension-hydration
description: Fix React form hydration mismatch caused by browser extensions (LastPass, 1Password, Bitwarden, Dashlane) injecting DOM into form fields after page load. Class-level fix pattern with mount-gate + Rules of Hooks ordering, plus a reliable headless-browser verification path.
---

# React Form Hydration Mismatch from Browser Extensions

When a password-manager extension (LastPass, 1Password, Bitwarden, Dashlane, …) injects DOM nodes into form fields after page load, React hydration fails on the form subtree. React then discards the client-side event handlers attached during hydration — including the form's `onSubmit` — and the form falls back to a **native HTML GET submit with credentials in the URL**:

```
GET /login?email=user@example.com&password=...
```

This is the single most common root cause of "form submits as GET with creds in URL" in any Next.js / React form app that real users log into.

## When to suspect this

- Form submits as `GET` to current URL with form fields as query params
- Server logs show `POST /api/auth/<action>` returning `401` intermittently or never
- Browser stack trace in `journalctl` (or `window.onerror` → your error reporter) contains:
  ```
  Hydration failed because the server rendered HTML didn't match the client.
  - <div data-lastpass-icon-root="" style={position:"relative",height:"0px"...}>
  ```
  The `data-lastpass-icon-root` div is the smoking gun — it's LastPass's icon-root wrapper that gets injected into every email/password field.

## Fix pattern: mount-gated render

The cleanest fix that survives all password managers: render a spinner on SSR + first client paint, render the real form only after `useEffect` fires. There is no SSR HTML to mismatch against extension-mutated DOM, so hydration always succeeds.

```tsx
"use client";
import { useEffect, useState } from "react";
import { useForm } from "react-hook-form";

export function AuthForm() {
  const [mounted, setMounted] = useState(false);
  useEffect(() => { setMounted(true); }, []);

  // CRITICAL: every hook call below must run on EVERY render, including
  // the SSR/first-client render when mounted=false. Returning early
  // before useForm() violates Rules of Hooks → React error #310
  // ("Rendered fewer hooks than expected") → error boundary fires →
  // "Something went wrong" page.
  const form = useForm({ defaultValues: { email: "", password: "" } });
  const { register, handleSubmit, formState: { errors } } = form;
  const onSubmit = handleSubmit(async (values) => { /* ... */ });

  if (!mounted) {
    return <Spinner aria-label="Loading form" />;
  }
  return <form onSubmit={onSubmit}>...</form>;
}
```

## Pitfalls (each cost a commit)

1. **Early return BEFORE hooks → React error #310.** Must call `useForm`, `useState`, `useEffect` (everything) on every render. Only the JSX return can be conditional.
2. **`next/dynamic({ ssr: false })` hangs in Next.js 16.2.9 + Turbopack dev.** The dynamic chunk loader never resolves on iOS Edge. Don't use it as a substitute for the mount-gate pattern.
3. **Turbopack dev serves stale bundles** (HMR 404s, no React fibers on DOM after page load). The mount-gate code is in your file, the page renders the spinner forever, and there are no console errors. Always verify client-side React behavior in a **production build**, not dev.

## Verification path (reliable)

```bash
cd /path/to/app
npm run build
PORT=3010 NODE_ENV=production npm start &
# wait for "Ready in XXXms"

# in a separate terminal, headless browser:
browser_navigate http://127.0.0.1:3010/login
browser_console  # check for React errors, check __next_f.length > 0
                 # check that elements have __reactFiber$ props
```

Pass criteria:
- `/login` HTML contains spinner, no `<form>` tag (SSR stage)
- After hydration: `document.querySelector('form')` is non-null, email + password inputs present
- Submitting the form fires `POST /api/auth/login` (NOT `GET /login?email=...`)
- No `Minified React error #310` in console

## Domain log signature to grep for

```bash
journalctl -u <service> --since "24 hours ago" | grep -A5 "Hydration failed"
# look for: data-lastpass-icon-root OR data-onepassword-icon-root OR
#           data-bitwarden-icon-root in the stack trace
```

If the diff is `data-lastpass-icon-root` with `style={position:"relative",height:"0px",width:"0px",display:"initial",float:"left"}` — that's LastPass specifically. Other managers use different attribute names but the pattern is identical.

## When NOT to use this fix

- Server Components (no hydration, no client handlers, no problem)
- Forms with no email/password fields (extensions only target those)
- Apps where password-manager users are explicitly out of scope (rare)

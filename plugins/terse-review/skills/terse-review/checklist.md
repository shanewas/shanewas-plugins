# Default Curated Checklist

40+ items grouped by category. Each lens subagent receives relevant subset.

## Security (S)

- S1: SQL string concatenation → use parameterized queries
- S2: `eval()` / `exec()` on user input
- S3: `os.system()` / `subprocess` with shell=True on user input
- S4: Hardcoded credentials (API keys, passwords, tokens)
- S5: `pickle.load()` / `yaml.load()` (without SafeLoader) on untrusted input
- S6: Open redirect: returning user-controlled URL in 3xx Location
- S7: Path traversal: `open(user_path)` without sanitization
- S8: SSRF: fetching user-controlled URL
- S9: XSS: `innerHTML = user_data` / `dangerouslySetInnerHTML={{__html: x}}`
- S10: Missing CSRF token on state-changing endpoints
- S11: JWT with `alg: none` accepted
- S12: Crypto: MD5/SHA1 for password hashing
- S13: `verify=False` on TLS requests
- S14: `chmod 777` / world-writable file creation
- S15: `child_process.exec` with user input

## Performance (P)

- P1: N+1 query (loop with `.get()` / `.find()` inside)
- P2: Synchronous file I/O in async path
- P3: `await` in tight loop that could be `Promise.all`
- P4: String concat in tight loop → use `''.join()` or builder
- P5: List `.append()` inside comprehension instead of generator
- P6: Repeated DOM queries → cache reference
- P7: Re-creating regex inside hot path
- P8: Missing index hint on large-table query
- P9: Eager fetch of relationship → use lazy/joinedload
- P10: Logging inside hot loop with f-string formatting (always formats even if log level disabled)

## Concurrency (C)

- C1: `time.sleep` in async code
- C2: Shared mutable state without lock
- C3: `await` between check and use (TOCTOU)
- C4: `Promise.then` without `.catch`
- C5: Goroutine without WaitGroup coordination
- C6: `Thread` without `daemon=True` and shutdown handler
- C7: Lock acquired in conditional path but not always released
- C8: `channel` send without select-default (deadlock risk)
- C9: Race: `if x: x.foo()` where x can be set to None between check and use

## Error handling (E)

- E1: Empty `except` / `catch` block
- E2: Broad `except Exception` swallowing
- E3: Returning None / `{}` / `[]` on error without logging
- E4: `try` without `except` or `finally` for cleanup
- E5: Logging error but continuing without user feedback
- E6: Fallback to mock/fake in production code (only OK in tests)
- E7: `except` then re-raise as generic error (loses context)
- E8: `panic()` / `process.exit()` deep in library code
- E9: HTTP 500 returned without body explaining what failed
- E10: Optional chaining `?.` hiding NPE in critical path

## Resource management (R)

- R1: File handle without `with` / `defer close()`
- R2: Database connection without pool/context manager
- R3: `goroutine` leak: spawned without termination signal
- R4: Unbounded queue/cache growth
- R5: Large list materialized when generator would do
- R6: Stream/Iterator not closed on early return
- R7: `malloc` / `new` without matching `free` / `delete`

## Naming & API (N)

- N1: Boolean param trap: `func(flag=true, value=x)` — keyword args required
- N2: Inconsistent naming (camelCase vs snake_case in same module)
- N3: Public function without docstring
- N4: Magic number without named constant
- N5: Boolean return + side effect in same function (`if check(): setup()`)
- N6: Mutable default argument (`def f(x=[])`)

## Type design (T)

- T1: `Optional[X]` not documented as nullable
- T2: Union of >3 types — use discriminated union / sealed class
- T3: Enum when set of literals would do
- T4: `any` / `interface{}` / `Object` in public API
- T5: Type that does too many things (4+ unrelated responsibilities)
- T6: Encapsulation violation: public field should be private with getter

## Tests (U)

- U1: Test depends on execution order
- U2: Test asserts no exception raised (too weak)
- U3: Test mocks the system under test
- U4: No test for error path
- U5: Snapshot test with stale snapshot
- U6: Test data not cleaned up (affects other tests)
- U7: Flaky test pattern (`time.sleep`, `setTimeout`, network call without mock)
- U8: Coverage gap on critical function (no test for `authenticate()`, `transfer_money()`)

## Comments (Cmt)

- Cmt1: Comment describes what (code does that) not why
- Cmt2: Stale comment (describes removed code)
- Cmt3: TODO/FIXME without owner or ticket
- Cmt4: Commented-out code (delete or restore)
- Cmt5: Docstring contradicts signature
- Cmt6: Comment with profanity or blame

## Regression (Rg)

Blast radius of the change. Every item requires a named caller — `path:line` — or it isn't a finding.

- Rg1: guard or validation added to a shared function, and a sibling caller legitimately passes what it now rejects
- Rg2: signature changed (param added/removed/reordered/made optional) with callers left unconverted
- Rg3: nullability or return shape flipped, readers unchanged
- Rg4: failure mode changed — throws where it returned, returns where it threw, or exception type no longer matches an existing `catch`
- Rg5: side-effect ordering between two stores changed, and a reader depends on the old sequence
- Rg6: early return added, skipping a side effect the old path always performed
- Rg7: condition broadened, so the code now fires for inputs it previously skipped
- Rg8: one shape defined in two places, only one side updated

## Structural gates (G)

Growth rules. Unlike the rest of this checklist these judge the *diff*, not the file — they fire on what the change adds, and they are `risk` not `nit`.

- G1: diff pushes a file from under 1000 lines to over 1000 → decompose before merging. Waive only when the resulting file is still clearly organized and the reason is stated.
- G2: new ad-hoc conditional or special-case branch bolted into an existing unrelated flow → design problem, not style. Push the logic behind its own helper, state machine, or policy.
- G3: restructuring that moves complexity around without deleting any → ask whether a reframing exists that removes whole branches, modes, or layers instead.

## How lenses use this

Each lens prompt in `lenses/*.md` references the relevant prefix:

- **bugs** lens → S*, C*, E*, R*
- **no-regression** lens → Rg*
- **silent-failures** lens → E*, R*
- **simplify** lens → N*, T*, P*, G*
- **type-design** lens → T*, N*
- **comments** lens → Cmt*
- **test-coverage** lens → U*
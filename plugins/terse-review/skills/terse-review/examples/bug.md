# 🔴 bug examples

Definite breakage. Confidence 90-100.

```python
# src/auth/login.py:42
user = db.users.find(email=request.email)
send_welcome(user.email)  # user can be None → AttributeError
```
→
```
src/auth/login.py:42: 🔴 bug: user can be null after .find(). Add guard before .email.
```

```typescript
// src/api/queue.ts:23
await fetch(url);  // no retry, no timeout
```
→
```
src/api/queue.ts:23: 🟡 risk: no retry on 429. Wrap in withBackoff(3).
```

```python
# src/db/queries.py:67
for user_id in user_ids:
    record = User.objects.get(id=user_id)  # N+1
    process(record)
```
→
```
src/db/queries.py:67: 🔴 bug: N+1 query in loop. Use User.objects.filter(id__in=user_ids).
```

```go
// internal/handler/auth.go:55
if user.Session != nil && user.Session.IsActive {
    token := user.Session.Token  // Session checked then used
}
```
→
```
internal/handler/auth.go:55: 🔴 bug: TOCTOU — Session can be cleared between check and use. Copy to local first.
```
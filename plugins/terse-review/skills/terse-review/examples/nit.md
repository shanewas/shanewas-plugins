# 🔵 nit + ❓ q examples

Style, naming, micro-opt. Or genuine questions.

## nit

```typescript
// src/api/handler.ts:88-140
export async function handleRequest(req, res) {
  // ... 50 lines of validation
  // ... 30 lines of normalization
  // ... 20 lines of persistence
  // ... 10 lines of notification
}
```
→
```
src/api/handler.ts:88-140: 🔵 nit: 50-line fn does 4 things. Extract validate/normalize/persist/notify.
```

```python
# src/util/time.py
SECONDS = 86400  # magic
```
→
```
src/util/time.py:5: 🔵 nit: magic 86400. Name: SECONDS_PER_DAY = 86400.
```

```typescript
// src/main.ts:200
const data = computeData();
function inner() {
  const data = fetchData();  // shadows outer
  return data;
}
```
→
```
src/main.ts:200: 🔵 nit: inner `data` shadows outer. Rename inner to `fresh`.
```

```python
# src/api/handler.py:55-67
# old validation block — commented out
# if not validate(req):
#     raise BadRequest
```
→
```
src/api/handler.py:55-67: 🔵 nit: commented-out code (12 lines). Delete — git has it.
```

## q

```typescript
// src/cache/store.ts:42
// handles edge case
if (key === null) return default;
```
→
```
src/cache/store.ts:42: ❓ q: comment says "handles edge case" — which one? Null key or empty string or both?
```

```python
# src/auth/login.py:80
def login(user, password):
    # legacy path
    if user.created_at < LEGACY_DATE:
        return legacy_login(user, password)
    return standard_login(user, password)
```
→
```
src/auth/login.py:80: ❓ q: when does the legacy path end? Is there a migration ticket?
```
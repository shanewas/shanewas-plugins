# 🟡 risk examples

Works but fragile. Confidence 80-89.

```typescript
// src/api/client.ts:67
try {
  const data = await fetch(url);
  return data.json();
} catch (e) {
  return null;  // swallowed
}
```
→
```
src/api/client.ts:67: 🟡 risk: empty catch returns null silently. Log error + request_id, then rethrow or return error response.
```

```python
# src/models/user.py:12
@dataclass
class User:
    email: Optional[str] = None  # when is None OK?
```
→
```
src/models/user.py:12: 🟡 risk: Optional[email] not documented. Add comment: OAuth users have email=None.
```

```python
# src/cache/store.py:88
_cache: dict = {}  # unbounded
def get(key):
    if key not in _cache:
        _cache[key] = expensive_compute(key)
    return _cache[key]
```
→
```
src/cache/store.py:88: 🟡 risk: unbounded cache growth. Add LRU bound (e.g., functools.lru_cache(maxsize=1024)).
```

```javascript
// src/components/list.tsx:200
{data.map((item, idx) => <Row key={idx} ... />)}  // index as key
```
→
```
src/components/list.tsx:200: 🟡 risk: index as React key — breaks on reorder/insert. Use item.id.
```
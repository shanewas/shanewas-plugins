# terse-review

Multi-lens code review. Terse output. Confidence floor 80.

## Invoke

```
/terse-review                  # review unstaged/branch diff
/terse-review src/foo.py       # review specific path
/terse-review src/api/         # review directory
```

## Output

```
Review: 7 findings (2 🔴 bug, 3 🟡 risk, 2 🔵 nit, 0 ❓). Confidence floor 80.

src/auth.py:42: 🔴 bug: user can be null after .find(). Add guard.
...
```

## Stop / switch mode

- "stop terse-review" → revert to verbose narrative review
- "normal mode" → same

## Optional config

Project root: drop `.review-rules.yaml` to add custom rules. Schema in `SKILL.md`.

```yaml
rules:
  - name: ban-console-log
    severity: nit
    pattern: 'console\.log\('
    message: use logger.info instead
  - name: max-fn-length
    severity: risk
    pattern: '^.{200,}$'
    message: function body over 200 chars — split
```
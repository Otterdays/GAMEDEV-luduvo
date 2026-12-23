<!-- Source: https://docs.luduvo.com/reference/Script/ -->

# Script

Global · `Script` · server and client scripts

Script holds script-instance helpers for the currently executing script.

## State
Property

```luau
State: <T>(initial: T) -> T
```

State returns a persistent state table for this script instance that survives hot reloads. Call it at most once per script with a table of default fields.

On the first run, State returns a shallow copy of `initial`. On reload, it preserves existing keys whose runtime value type still matches `initial` and fills in any missing or type-changed keys from `initial`.

> **Example**

```luau
-- Server script.
local state = Script.State({ score = 0, round = 1 })
state.score += 10
print(state.score, state.round)
```

Errors (2)

| Error | When |
| --- | --- |
| `Script.State can only be called once per script` | Called a second time in the same script run. |
| `Script.State must be called from a script` | Called outside a script instance. |

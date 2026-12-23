<!-- Source: https://docs.luduvo.com/reference/types/KeybindChange/ -->

# KeybindChange

Type

```luau
type KeybindChange = {
    read Action: PlayerAction,
    read Outcome: KeybindOutcome,
    read Key: InputName?,
    read Previous: InputName?,
    read StolenFrom: PlayerAction?,
}
```

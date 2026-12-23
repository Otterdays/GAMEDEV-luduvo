<!-- Source: https://docs.luduvo.com/reference/Character/ -->

# Character

Class · server and client scripts

Character marks a character root entity and controls its movement state machine (`CharacterState`: `"Running"`, `"FreeFall"`, `"Jumping"`, `"Climbing"`, `"Swimming"`, `"Seated"`, `"Ragdoll"`, `"FallingDown"`, `"GettingUp"`, `"Dead"`, `"PlatformStanding"`, or `"Physics"`).

> **Example**

```luau
-- Server script: put a character into Ragdoll and read its state.
local npc = assert(Prefabs.Spawn("Character"))
local character = assert(npc.Character)
character:SetState("Ragdoll")
print(character.State)
```

## State
PropertyRead only

```luau
State: CharacterState?
```

State is the character's current `CharacterState`, or nil on a character created with `CharacterPhysics` before its first physics step assigns a body.

**Default** `"FreeFall"`

## SetState
Method

```luau
SetState(state: CharacterState) -> ()
```

SetState transitions the character into `state`, even when automatic entry into that state was disabled with [SetStateEnabled](#SetStateEnabled). Passing `"Dead"` kills the character.

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
local character = assert(npc.Character)
character:SetState("Jumping")
```

## GetStateEnabled
Method

```luau
GetStateEnabled(state: CharacterState) -> boolean
```

GetStateEnabled returns whether the character is allowed to enter `state` automatically.

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
local character = assert(npc.Character)
print(character:GetStateEnabled("Jumping"))
```

## SetStateEnabled
Method

```luau
SetStateEnabled(state: CharacterState, enabled: boolean) -> ()
```

SetStateEnabled sets whether the character may enter `state` automatically. Disabling `"Jumping"` ignores jump input; disabling `"GettingUp"` keeps a ragdolled character down; disabling `"Swimming"` lets a character walk on the floor underwater. Disabling `"Dead"` does not keep a character alive.

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
local character = assert(npc.Character)
character:SetStateEnabled("Jumping", false)
character:SetStateEnabled("Ragdoll", false)
```

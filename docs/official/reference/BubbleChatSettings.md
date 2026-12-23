<!-- Source: https://docs.luduvo.com/reference/BubbleChatSettings/ -->

# BubbleChatSettings

Class · server and client scripts

BubbleChatSettings is the replicated world singleton at [`World.BubbleChatSettings`](../World/#BubbleChatSettings) that configures world-space chat bubbles displayed over speaking characters and via [`Chat.ShowBubble`](../Chat/#ShowBubble).

> **Example**

```luau
-- Server script.
World.BubbleChatSettings = { Enabled = true, MaxBubbles = 4, Distance = 60, Duration = 6 }
print(World.BubbleChatSettings.MaxBubbles)
```

## Enabled
Property

```luau
Enabled: boolean
```

Enabled toggles built-in overhead chat bubbles on and off.

**Default** `true`

## MaxBubbles
Property

```luau
MaxBubbles: number
```

MaxBubbles is the maximum number of stacked bubbles shown above one entity at once, as a whole number from 1 to 16.

**Default** `4`

## Distance
Property

```luau
Distance: number?
```

Distance is an optional positive override for the maximum camera distance, in units, at which chat bubbles stay visible. When nil, the platform default distance applies.

**Default** `nil`

## Duration
Property

```luau
Duration: number?
```

Duration is an optional positive override for how long each chat bubble remains visible, in seconds. When nil, the platform default duration applies.

**Default** `nil`

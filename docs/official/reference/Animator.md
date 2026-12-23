<!-- Source: https://docs.luduvo.com/reference/Animator/ -->

# Animator

Class · server and client scripts

Animator plays and blends skeletal animation clips on a character entity. A newly spawned `Character` receives its `Animator` view on its first physics step.

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
task.wait()
local animator = assert(npc.Animator)
animator:Play("sit", 0.2)
```

## FadeOut
Property

```luau
FadeOut: number
```

FadeOut is the default cross-fade duration, in seconds, used when stopping or replacing a clip without passing an explicit `fade` argument.

## Layers
PropertyRead only

```luau
Layers: AnimLayers
```

Layers exposes the animation layer table that blends poses together on this character. The engine owns layers below `Animation.FirstScriptLayer`; scripts write layers from `Animation.FirstScriptLayer` to 8, or assign nil to clear a layer.

A layer table has a `Clip` name and optional `Time` in seconds (default 0), `Weight` from 0 to 1 (default 1), `Speed` from 0 to 2.55 (default 1), `Mask` ([`Animation.Part`](../Animation/#Part) bitmask, default 0 for whole body), `Loop` (default false), and `Additive` (default false).

> **Example**

```luau
-- Server script: blend a looping climb into a character's pose.
local npc = assert(Prefabs.Spawn("Character"))
task.wait()
local layers = assert(npc.Animator).Layers
local layer = Animation.FirstScriptLayer
layers[layer] = { Clip = "climb", Weight = 0.5, Loop = true }
layers[layer] = nil
```

## ActiveClip
PropertyRead only

```luau
ActiveClip: string?
```

ActiveClip is the name of the clip currently playing via [Play](#Play), or nil when no scripted clip is active.

## Play
Method

```luau
Play(clip: string, fade: number?, speed: number?) -> ()
```

Play starts playing `clip` in place of locomotion animations until [Stop](#Stop) is called. `fade` sets the blend-in time in seconds (defaults to the walk fade), and `speed` multiplies the playback rate (defaults to 1).

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
task.wait()
assert(npc.Animator):Play("sit", 0.2, 1)
```

## Stop
Method

```luau
Stop(fade: number?) -> ()
```

Stop stops the scripted clip so locomotion animations resume, fading out over `fade` seconds (defaults to [FadeOut](#FadeOut)).

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
task.wait()
local animator = assert(npc.Animator)
animator:Play("sit")
animator:Stop(0.2)
```

## ClipWeight
Method

```luau
ClipWeight(clip: string) -> number?
```

ClipWeight returns how much of the character's current pose `clip` contributes, from 0 to 1, or nil when no clip with that name is active.

> **Example**

```luau
-- Server script.
local npc = assert(Prefabs.Spawn("Character"))
task.wait()
local animator = assert(npc.Animator)
animator:Play("sit")
print(animator:ClipWeight("sit"))
```

## MarkerReached
PropertyRead only

```luau
MarkerReached: ComponentSignal<string, string>
```

MarkerReached fires with `(clip, marker)` when a playing animation passes a named marker imported from a glTF clip's `extras.markers` list (up to 16 entries). Only clients load clip assets, so only client scripts receive markers from clip assets.

> **Example**

```luau
-- Client script.
Component.Animator.Added:Connect(function(character: Entity)
    character:On(Component.Animator.MarkerReached, function(clip: string, marker: string)
        print(clip, marker)
    end)
end)
```

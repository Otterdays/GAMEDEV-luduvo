<!-- Source: https://docs.luduvo.com/reference/Sound/ -->

# Sound

Class · server and client scripts

Sound plays an audio clip on an entity, either in 2D or positioned in 3D space when the entity has `Position`. Pair it with `SoundBus`, `SoundAttenuation`, `SoundCone`, and `SoundPolyphony` to configure mixer routing and roll-off. For fire-and-forget effects, see [`Audio`](../Audio/).

> **Example**

```luau
-- Server script in a part: play a sound clip.
local sound = self:Add(Component.Sound)
sound.SoundId = "144115188075855954"
sound:Play()
```

## SoundId
Property

```luau
SoundId: string
```

SoundId is the asset id of the audio clip as a string of digits such as `"144115188075855954"`. Write it in quotes so precision is not lost.

**Default** `"0"`

## Volume
Property

```luau
Volume: number
```

Volume is the playback gain multiplier; 0 is silent and 1 is recorded loudness.

**Default** `0.5`

## PlaybackSpeed
Property

```luau
PlaybackSpeed: number
```

PlaybackSpeed scales playback rate and pitch: 2 plays one octave up and 0.5 one octave down. Values below 0.05 clamp to 0.05.

**Default** `1`

## Playing
PropertyRead only

```luau
Playing: boolean
```

Playing is true while the clip is actively playing. It turns false when a non-looping clip reaches the end, [Pause](#Pause) or [Stop](#Stop) is called, or playback fails via [Failed](#Failed).

**Default** `false`

## Looped
Property

```luau
Looped: boolean
```

Looped repeats the clip automatically when it reaches the end. Setting it to false during playback lets the current pass finish.

**Default** `false`

## Paused
PropertyRead only

```luau
Paused: boolean
```

Paused is true while playback is paused partway through. [Pause](#Pause) sets it; [Resume](#Resume) and [Stop](#Stop) clear it.

**Default** `false`

## Play
Method

```luau
Play() -> ()
```

Play starts the sound's clip from the beginning.

> **Example**

```luau
-- Server script in a part.
local sound = self:Add(Component.Sound)
sound.SoundId = "144115188075855954"
sound:Play()
print(sound.Playing)
```

## Pause
Method

```luau
Pause() -> ()
```

Pause pauses playback and keeps the current position in the clip.

> **Example**

```luau
-- Server script in a part.
local sound = self:Add(Component.Sound)
sound.SoundId = "144115188075855954"
sound.Looped = true
sound:Play()
sound:Pause()
print(sound.Playing, sound.Paused)
```

## Resume
Method

```luau
Resume() -> ()
```

Resume continues a paused clip from where [Pause](#Pause) stopped it.

> **Example**

```luau
-- Server script in a part.
local sound = self:Add(Component.Sound)
sound.SoundId = "144115188075855954"
sound.Looped = true
sound:Play()
sound:Pause()
sound:Resume()
```

## Stop
Method

```luau
Stop() -> ()
```

Stop stops playback and resets the position to the start of the clip.

> **Example**

```luau
-- Server script in a part.
local sound = self:Add(Component.Sound)
sound.SoundId = "144115188075855954"
sound.Looped = true
sound:Play()
sound:Stop()
print(sound.Playing)
```

## Finished
PropertyRead only

```luau
Finished: ComponentSignal<>
```

Finished fires with no arguments when a non-looping clip finishes playing to the end.

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ Sound = { SoundId = "144115188075855954" } })
emitter:On(Component.Sound.Finished, function()
    print("clip done")
end)
```

## Failed
PropertyRead only

```luau
Failed: ComponentSignal<SoundFailReason>
```

Failed fires with a `SoundFailReason` string (`"EmptyId"`, `"InvalidId"`, `"NotFound"`, `"DecodeFailed"`, or `"NoDevice"`) when loading or playing the audio clip fails.

> **Example**

```luau
-- Server script.
local emitter = World.Spawn({ Sound = { SoundId = "144115188075855954" } })
emitter:On(Component.Sound.Failed, function(reason)
    print("sound failed:", reason)
end)
```

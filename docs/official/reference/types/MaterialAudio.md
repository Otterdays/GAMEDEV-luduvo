<!-- Source: https://docs.luduvo.com/reference/types/MaterialAudio/ -->

# MaterialAudio

Type

MaterialAudio configures footstep or impact sounds.

## Clips
Field

```luau
Clips: { string }
```

Clips is an array of 1 to 4 audio asset ID strings.

## Gain
Field

```luau
Gain: number?
```

Gain is the volume multiplier, at least 0 (default 1).

## PitchSpread
Field

```luau
PitchSpread: number?
```

PitchSpread is the random playback speed variation around 1, from 0 to 0.9 (default 0).

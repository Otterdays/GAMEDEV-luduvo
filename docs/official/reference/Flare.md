<!-- Source: https://docs.luduvo.com/reference/Flare/ -->

# Flare

Class · server and client scripts

Flare controls the world's sun lens flare and sun rays. Access it through [`World.Flare`](../World/#Flare).

> **Example**

```luau
-- Server script.
World.Flare.Intensity = 0.8
World.Flare.Scale = 1.2
World.Flare.Tint = Color.new(1, 0.95, 0.85)
```

## Intensity
Property

```luau
Intensity: number
```

Intensity is the brightness, from 0 to 10, of the sun lens flare and sun rays; 0 turns both off.

**Default** `1`

## Scale
Property

```luau
Scale: number
```

Scale multiplies the size of every lens flare element, from 0.1 to 5.

**Default** `1`

## Tint
Property

```luau
Tint: Color
```

Tint is the color tint of the lens flare and sun rays.

**Default** `Color.White`

## Ghost
Property

```luau
Ghost: number
```

Ghost is the brightness, from 0 to 10, of the secondary reflections of the sun lens flare. 0 keeps only the main flare disk.

**Default** `1`

## Rays
Property

```luau
Rays: number
```

Rays is the brightness, from 0 to 10, of the sun rays shining past clouds and objects. Rays draw at graphics quality Level 6 and above.

**Default** `0.25`

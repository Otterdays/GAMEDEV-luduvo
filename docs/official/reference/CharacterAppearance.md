<!-- Source: https://docs.luduvo.com/reference/CharacterAppearance/ -->

# CharacterAppearance

Class · server and client scripts

CharacterAppearance overrides a character's body meshes, face and clothing textures, and limb colors. Read and write it through `character.CharacterAppearance`.

> **Example**

```luau
-- Server script.
local chr = World.Spawn({
    CharacterAppearance = { HeadColor = Color.White },
})
local look = chr.CharacterAppearance
if look then
    look.TorsoColor = Color.new(0.2, 0.4, 0.8)
end
```

## BodyHead
Property

```luau
BodyHead: string
```

BodyHead is the asset id of the head mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## BodyTorso
Property

```luau
BodyTorso: string
```

BodyTorso is the asset id of the torso mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## BodyLeftArm
Property

```luau
BodyLeftArm: string
```

BodyLeftArm is the asset id of the left arm mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## BodyRightArm
Property

```luau
BodyRightArm: string
```

BodyRightArm is the asset id of the right arm mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## BodyLeftLeg
Property

```luau
BodyLeftLeg: string
```

BodyLeftLeg is the asset id of the left leg mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## BodyRightLeg
Property

```luau
BodyRightLeg: string
```

BodyRightLeg is the asset id of the right leg mesh, or `"0"` for the bundled mesh.

**Default** `"0"`

## Face
Property

```luau
Face: string
```

Face is the asset id of the face texture, or `"0"` for none.

**Default** `"0"`

## Shirt
Property

```luau
Shirt: string
```

Shirt is the asset id of the clothing texture on the torso and arms, or `"0"` for none.

**Default** `"0"`

## Pants
Property

```luau
Pants: string
```

Pants is the asset id of the clothing texture on the legs, or `"0"` for none.

**Default** `"0"`

## HeadColor
Property

```luau
HeadColor: Color?
```

HeadColor is the color of the `Head` part when the part has no `Color` of its own, or `nil` for the default head color.

**Default** `nil`

## TorsoColor
Property

```luau
TorsoColor: Color?
```

TorsoColor is the color of the `Torso` part when the part has no `Color` of its own, or `nil` for the default torso color.

**Default** `nil`

## LeftArmColor
Property

```luau
LeftArmColor: Color?
```

LeftArmColor is the color of the `LeftArm` part when the part has no `Color` of its own, or `nil` for the default left-arm color.

**Default** `nil`

## RightArmColor
Property

```luau
RightArmColor: Color?
```

RightArmColor is the color of the `RightArm` part when the part has no `Color` of its own, or `nil` for the default right-arm color.

**Default** `nil`

## LeftLegColor
Property

```luau
LeftLegColor: Color?
```

LeftLegColor is the color of the `LeftLeg` part when the part has no `Color` of its own, or `nil` for the default left-leg color.

**Default** `nil`

## RightLegColor
Property

```luau
RightLegColor: Color?
```

RightLegColor is the color of the `RightLeg` part when the part has no `Color` of its own, or `nil` for the default right-leg color.

**Default** `nil`

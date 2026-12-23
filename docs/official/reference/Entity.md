<!-- Source: https://docs.luduvo.com/reference/Entity/ -->

# Entity

Class · server and client scripts

Entity is a node in the scene tree: a part, a light, a sound, a character, or a user interface element. It has core hierarchy properties (`Name`, `Parent`, `Visible`, `Active`), transform helpers, component and relationship methods, and component views accessed by name such as `entity.Body` or `entity.PathFollower`.

Reading a missing member name raises an error. Find a child once with [Find](#Find) and cache the reference, or yield with [WaitFor](#WaitFor) for an entity that replicates after the script starts.

See [calling engine functions](../pages/calling/), [engine errors](../pages/errors/), [entity properties and components](../pages/components/), and [network authority and replication](../pages/authority/); see [input entities](../pages/input-entities/) for `InputContext`, [`InputAction`](../InputAction/), and `InputBinding`.

## Name
Property

```luau
Name: string
```

Name is the name of this entity in the scene tree, at most 65535 bytes.

**Default** `""`

## Parent
Property

```luau
Parent: Entity | WorldType
```

Parent is the parent of this entity, or `World` for an entity at the top of the place, including a spawned character. Assign `World` to move an entity to the top. A destroyed entity reads nil, and writing its `Parent` is an error.

> **Effects**

- The entity keeps its world position and rotation; its local offset changes to match the new parent.
- Assigning nil raises an error; assign `World` to move an entity to the top.

> **Example**

```luau
-- Server script in a part.
local lamp = World.Spawn({ Shape = "Box" })
lamp.Parent = self
lamp.Parent = World
print(lamp.Parent == self) -- prints false
```

## Visible
Property

```luau
Visible: boolean
```

Visible controls whether this entity and its subtree render (and, for 2D UI elements, receive pointer input). On 3D entities, setting Visible to false sets [RenderDisabled](../Entity/#RenderDisabled).

**Default** `true`

## Active
Property

```luau
Active: boolean
```

Active controls whether this entity is active in the scene hierarchy. Setting Active to false disables simulation participation for the entity and its subtree.

**Default** `true`

## Material
Property

```luau
Material: string
```

Material is the surface material identifier string assigned to this entity. See [`Materials`](../Materials/) to register or inspect material entries.

**Default** `""`

## InputMove
PropertyClient only

```luau
InputMove: boolean
```

InputMove lets the local character walk and jump with movement keys, the left stick, and an [`InputAction`](../InputAction/) whose [Drives](../InputAction/#Drives) is `"Move"` or `"Jump"`. It applies on the client's active camera (`World.Viewport.Camera`), which starts with it true.

**Default** `false`

## InputSteer
PropertyClient only

```luau
InputSteer: boolean
```

InputSteer lets the mouse, camera keys, right stick, and touch steer the [`CameraOrbit`](../CameraOrbit/) or `CameraFly` rig on this camera. Set it to false to drive the camera rig strictly from script.

**Default** `false`

## ViewSource
PropertyClient only

```luau
ViewSource: Entity?
```

ViewSource is the camera entity whose view this screen renders, or nil for none.

**Default** `nil`

## IsAlive
Method

```luau
IsAlive() -> boolean
```

IsAlive returns true until the entity is destroyed, then false.

> **Example**

```luau
-- Server script in a part.
local coin = World.Spawn({ Shape = "Box" })
coin:Destroy()
print(coin:IsAlive()) -- prints false
```

## Destroy
Method

```luau
Destroy() -> ()
```

Destroy deletes the entity and all its descendants immediately and disconnects their signal connections. Calling it on an already destroyed entity is a no-op.

> **Example**

```luau
-- Server script in a part.
local bullet = World.Spawn({ Shape = "Box" })
bullet:Destroy()
print(bullet:IsAlive()) -- prints false
```

## Clone
Method

```luau
Clone(init: SpawnInit?) -> Entity
```

Clone duplicates this entity and its descendants with new ids and no parent (unless set via optional `init`). Cloned scripts start their own instances with `self` bound to the clone.

> **Example**

```luau
-- Server script in a part.
local crate = World.Spawn({ Shape = "Box", Position = Vector3.Zero })
crate.Name = "Crate"
local copy = crate:Clone({ Position = Vector3.new(0, 5, 0) })
copy.Parent = World
print(copy.Name, copy == crate) -- prints Crate false
```

## Set
Method

```luau
Set(init: SpawnInit) -> ()
```

Set applies a `SpawnInit` table of component fields, tags, and core properties to this entity in one call.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Shape = "Box", Position = Vector3.Zero })
part:Set({ Name = "Beacon", Color = Color.fromRGB(255, 200, 40) })
print(part.Name)
```

## Add
Property

```luau
Add: <T>(self: Entity, component: Component<T>) -> T
```

Add attaches a component or tag from `Component` (or a component returned by [`World.DefineComponent`](../World/#DefineComponent)) to this entity and returns its component view.

> **Example**

```luau
-- Server script.
local lamp = World.Spawn({ Position = Vector3.Zero })
local light = lamp:Add(Component.Light)
light.Range = 24
print(lamp:Has(Component.Light))
```

## Remove
Method

```luau
Remove(...: ComponentHandle | PairHandle) -> ()
```

Remove detaches one or more components, tags, or relationship pairs from this entity.

> **Example**

```luau
-- Server script.
local lamp = World.Spawn({ Position = Vector3.Zero, Light = {} })
lamp:Remove(Component.Light)
print(lamp:Has(Component.Light)) -- prints false
```

## Has
Method

```luau
Has(component: ComponentHandle | PairHandle) -> boolean
```

Has returns true when this entity currently has the given component, tag, or relationship pair.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.Zero, Shape = "Box" })
print(part:Has(Component.Position)) -- prints true
```

## Target
Method

```luau
Target(rel: ComponentHandle, index: number?) -> Entity?
```

Target returns the `index`-th target entity (default 1) paired with this entity under relationship `rel`, or nil when none exists.

> **Example**

```luau
-- Server script.
local Follows = World.DefineComponent("FollowsTargetDoc")
local a = World.Spawn({})
local b = World.Spawn({})
a:Add(World.Pair(Follows, b))
print(a:Target(Follows) == b)
```

## Targets
Method

```luau
Targets(rel: ComponentHandle) -> { Entity }
```

Targets returns an array of every target entity paired with this entity under relationship `rel`.

> **Example**

```luau
-- Server script.
local Ally = World.DefineComponent("AllyTargetsDoc")
local a = World.Spawn({})
local b = World.Spawn({})
a:Add(World.Pair(Ally, b))
print(#a:Targets(Ally))
```

## Pair
Property

```luau
Pair: <T>(self: Entity, rel: Component<T>, target: Entity) -> T?
```

Pair returns the data view of the relationship pair `(rel, target)` on this entity, or nil when the entity does not have that pair.

> **Example**

```luau
-- Server script.
local Trust = World.DefineComponent("TrustPairDoc", { Score = 0 })
local a = World.Spawn({})
local b = World.Spawn({})
local edge = a:Add(World.Pair(Trust, b))
edge.Score = 5
local readBack = a:Pair(Trust, b)
print(readBack and readBack.Score)
```

## Pairs
Property

```luau
Pairs: <T>(self: Entity, rel: Component<T>) -> (() -> (Entity, T))
```

Pairs returns an iterator yielding `(target, data)` for every entity paired with this entity under relationship `rel`.

> **Example**

```luau
-- Server script.
local Link = World.DefineComponent("LinkPairsDoc", { Weight = 1 })
local a = World.Spawn({})
local b = World.Spawn({})
a:Add(World.Pair(Link, b))
for target, data in a:Pairs(Link) do
    print(target == b, data.Weight)
end
```

## Children
Method

```luau
Children() -> { Entity }
```

Children returns an array of this entity's direct child entities.

> **Example**

```luau
-- Server script.
local group = World.Spawn({})
local child = World.Spawn({})
child.Parent = group
print(#group:Children())
```

## Descendants
Method

```luau
Descendants() -> { Entity }
```

Descendants returns an array of every descendant entity under this entity, top level first.

> **Example**

```luau
-- Server script.
local root = World.Spawn({})
local child = World.Spawn({})
child.Parent = root
local leaf = World.Spawn({})
leaf.Parent = child
print(#root:Descendants())
```

## Find
Method

```luau
Find(path: string) -> Entity?
```

Find resolves a child name or slash-separated relative path (supporting `..` for the parent) from this entity and returns the matching entity, or nil.

> **Example**

```luau
-- Server script.
local rig = World.Spawn({})
local hand = World.Spawn({ Name = "Hand" })
hand.Parent = rig
print(rig:Find("Hand") == hand)
```

## FindDescendant
Method

```luau
FindDescendant(name: string) -> Entity?
```

FindDescendant searches every level below this entity for the first descendant with the given `name`, returning it or nil.

> **Example**

```luau
-- Server script.
local root = World.Spawn({})
local child = World.Spawn({})
child.Parent = root
local tip = World.Spawn({ Name = "Tip" })
tip.Parent = child
print(root:FindDescendant("Tip") == tip)
```

## FindAncestor
Method

```luau
FindAncestor(component: ComponentHandle) -> Entity?
```

FindAncestor walks up the parent chain and returns the nearest ancestor that has `component`, or nil when none does.

> **Example**

```luau
-- Server script.
local root = World.Spawn({ Position = Vector3.Zero, Shape = "Box" })
local child = World.Spawn({})
child.Parent = root
print(child:FindAncestor(Component.Shape) == root)
```

## WaitFor
Method

```luau
WaitFor(path: string, seconds: number?) -> Entity?
```

WaitFor yields until the relative `path` from this entity resolves to an entity or `seconds` elapse, returning the entity or nil.

> **Example**

```luau
-- Server script.
local parent = World.Spawn({})
local child = World.Spawn({ Name = "Door" })
child.Parent = parent
print(parent:WaitFor("Door", 1) == child)
```

## IsDescendantOf
Method

```luau
IsDescendantOf(other: Entity | WorldType) -> boolean
```

IsDescendantOf returns true when this entity is below `other` in the tree. Every live entity is a descendant of `World`; a destroyed one is a descendant of nothing.

> **Example**

```luau
-- Server script in a part.
local box = World.Spawn({ Shape = "Box" })
box.Parent = self
print(box:IsDescendantOf(self)) -- prints true
print(box:IsDescendantOf(World)) -- prints true
box:Destroy()
print(box:IsDescendantOf(World)) -- prints false
```

## ToGlobal
Method

```luau
ToGlobal(localPoint: Vector3) -> Vector3
```

ToGlobal transforms `localPoint` from this entity's local frame into world space.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.new(10, 0, 0), Rotation = Rotation.Identity })
print(part:ToGlobal(Vector3.new(0, 2, 0)))
```

## ToLocal
Method

```luau
ToLocal(worldPoint: Vector3) -> Vector3
```

ToLocal transforms `worldPoint` from world space into this entity's local frame.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.new(10, 0, 0), Rotation = Rotation.Identity })
print(part:ToLocal(Vector3.new(10, 2, 0)))
```

## ToGlobalDirection
Method

```luau
ToGlobalDirection(dir: Vector3) -> Vector3
```

ToGlobalDirection rotates direction vector `dir` from this entity's local frame into world space without applying translation.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.Zero, Rotation = Rotation.fromAxisAngle(Vector3.YAxis, 90) })
print(part:ToGlobalDirection(Vector3.new(0, 0, -1)))
```

## ToLocalDirection
Method

```luau
ToLocalDirection(dir: Vector3) -> Vector3
```

ToLocalDirection rotates direction vector `dir` from world space into this entity's local frame without applying translation.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.Zero, Rotation = Rotation.fromAxisAngle(Vector3.YAxis, 90) })
print(part:ToLocalDirection(Vector3.new(-1, 0, 0)))
```

## MoveTo
Method

```luau
MoveTo(position: Vector3, rotation: Rotation?, options: MoveOptions?) -> ()
```

MoveTo moves this entity and its subtree to `position` and optional `rotation`. Pass [`MoveOptions`](../types/MoveOptions/) (`{ RelativeTo = "Parent" }`) to interpret the target pose relative to the entity's parent instead of world space.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Position = Vector3.Zero, Rotation = Rotation.Identity, Shape = "Box" })
part:MoveTo(Vector3.new(0, 5, 0), Rotation.fromAxisAngle(Vector3.YAxis, 90))
```

## Emit
Method

```luau
Emit(name: string, ...: any) -> ()
```

Emit fires the named custom signal on this entity, passing any extra arguments to connected handlers.

> **Example**

```luau
-- Server script in a part.
local box = World.Spawn({ Shape = "Box" })
box:GetSignal("Scored"):Connect(function(points: number)
    print(points)
end)
box:Emit("Scored", 10)
```

## GetSignal
Method

```luau
GetSignal(name: string) -> Signal<...any>
```

GetSignal returns the named custom [`Signal`](../types/Signal/) on this entity, creating it on first use. Fire it with [Emit](#Emit).

> **Example**

```luau
-- Server script in a part.
local box = World.Spawn({ Shape = "Box" })
local sig = box:GetSignal("Ping")
sig:Connect(function(msg: string)
    print(msg)
end)
box:Emit("Ping", "ready")
```

## On
Method

```luau
On(signal: any, fn: (...any) -> ()) -> Connection
```

On connects `fn` to an entity or component signal scoped to this entity and returns a [`Connection`](../types/Connection/).

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Shape = "Box" })
local conn = part:On(Entity.NameChanged, function()
    print("renamed to", part.Name)
end)
part.Name = "Crate"
conn:Disconnect()
```

## Once
Method

```luau
Once(signal: any, fn: (...any) -> ()) -> Connection
```

Once connects a one-shot handler to an entity or component signal on this entity that automatically disconnects after firing once.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Shape = "Box" })
part:Once(Entity.Destroyed, function()
    print("destroyed once")
end)
part:Destroy()
```

## Wait
Method

```luau
Wait(signal: any, seconds: number?) -> (boolean, ...any)
```

Wait yields until `signal` fires on this entity or `seconds` elapse, returning `true` and any signal arguments on fire or `false` on timeout.

> **Example**

```luau
-- Server script.
local part = World.Spawn({ Shape = "Box" })
local fired = part:Wait(Entity.NameChanged, 0)
print(fired)
```

## Override
MethodClient only

```luau
Override(target: any, value: any) -> ()
```

Override sets a client-only presentation override on this entity without changing replicated server state.

> **Example**

```luau
-- Client script.
local part = World.Spawn({ Position = Vector3.Zero, Shape = "Box", Color = Color.White })
part:Override(Component.Color, Color.fromRGB(255, 80, 80))
```

## GetOverride
MethodClient only

```luau
GetOverride(target: any) -> any
```

GetOverride returns the active client-only presentation override for `target` on this entity, or nil when none is set.

> **Example**

```luau
-- Client script.
local part = World.Spawn({ Position = Vector3.Zero, Shape = "Box", Color = Color.White })
part:Override(Component.Color, Color.Black)
print(part:GetOverride(Component.Color))
```

## ClearOverride
MethodClient only

```luau
ClearOverride(target: any) -> ()
```

ClearOverride removes a client-only presentation override for `target` on this entity so replicated state shows again.

> **Example**

```luau
-- Client script.
local part = World.Spawn({ Position = Vector3.Zero, Shape = "Box", Color = Color.White })
part:Override(Component.Color, Color.Black)
part:ClearOverride(Component.Color)
```

## NameChanged
PropertyRead only

```luau
NameChanged: ComponentSignal<>
```

NameChanged fires with no arguments once per frame in which this entity's [Name](#Name) changed. Connect with `entity:On(Entity.NameChanged, fn)`.

## ParentChanged
PropertyRead only

```luau
ParentChanged: ComponentSignal<>
```

ParentChanged fires with no arguments once per frame in which this entity's [Parent](#Parent) changed. Connect with `entity:On(Entity.ParentChanged, fn)`.

## VisibleChanged
PropertyRead only

```luau
VisibleChanged: ComponentSignal<>
```

VisibleChanged fires with no arguments once per frame in which this entity's [Visible](#Visible) changed. Connect with `entity:On(Entity.VisibleChanged, fn)`.

## ActiveChanged
PropertyRead only

```luau
ActiveChanged: ComponentSignal<>
```

ActiveChanged fires with no arguments once per frame in which this entity's [Active](#Active) changed. Connect with `entity:On(Entity.ActiveChanged, fn)`.

## ChildAdded
PropertyRead only

```luau
ChildAdded: ComponentSignal<Entity>
```

ChildAdded fires with the child when an entity becomes a direct child of this one. Deeper descendants do not fire it.

> **Example**

```luau
-- Server script in a part.
self:On(Entity.ChildAdded, function(child: Entity)
    print("added " .. child.Name)
end)
local lamp = World.Spawn({ Shape = "Box" })
lamp.Name = "Lamp"
lamp.Parent = self
```

## ChildRemoved
PropertyRead only

```luau
ChildRemoved: ComponentSignal<Entity>
```

ChildRemoved fires with the child when a direct child moves to another parent or is destroyed. A destroyed child cannot be indexed, but keeps its table-key identity for cleanup.

> **Example**

```luau
-- Server script in a part.
local lamp = World.Spawn({ Shape = "Box" })
lamp.Name = "Lamp"
lamp.Parent = self
self:On(Entity.ChildRemoved, function(child: Entity)
    print(child == lamp)
end)
lamp:Destroy()
```

## Destroyed
PropertyRead only

```luau
Destroyed: ComponentSignal<>
```

Destroyed fires with no arguments once after this entity is destroyed. Connect it from another script, because a script's own connections disconnect when its entity is destroyed.

> **Example**

```luau
-- Server script in a part.
local coin = World.Spawn({ Shape = "Box" })
coin:On(Entity.Destroyed, function()
    print("coin removed")
end)
coin:Destroy()
```

## AeroSurface

### Area
Property

```luau
Area: number
```

Area is the wing area in square units. Every physics step, lift is `0.5 * 0.00129 * Area * speed ^ 2 * C_L` (with fixed air density `0.00129`) and drag is the same with `C_D`. `speed` is only the airflow across the span (the part's X axis); the chord runs along -Z and lift acts toward the part's +Y. On an assembly member the forces push the whole assembly.

**Default** `1`

> **Example**

```luau
-- Server script in a flat wing part, so it glides instead of dropping.
self.Size = Vector3.new(8, 0.2, 2)
self:Add(Component.AeroSurface)
local aero = self.AeroSurface
if aero then
    aero.Area = 16
end
self.Velocity = Vector3.new(0, 0, -60)
```

### CenterOfPressure
Property

```luau
CenterOfPressure: vector
```

CenterOfPressure is the point where lift and drag act, in the part's frame relative to its position. An offset from the center of mass makes lift and drag turn the body.

**Default** `Vector3.new(0, 0, 0)`

### InducedDragFactor
Property

```luau
InducedDragFactor: number
```

InducedDragFactor is the drag coefficient a wing adds per squared lift coefficient: `C_D = ZeroLiftDrag + InducedDragFactor * C_L ^ 2`.

**Default** `0.3183`

### LiftSlope
Property

```luau
LiftSlope: number
```

LiftSlope is the lift coefficient a wing gains per radian of angle of attack (the angle between the airflow and the chord): `C_L = LiftSlope * math.rad(angle)` up to `StallAngle` (which is in degrees).

**Default** `6.28`

### StallAngle
Property

```luau
StallAngle: number
```

StallAngle is the angle of attack in degrees past which a wing's lift coefficient stops growing.

**Default** `15`

### ZeroLiftDrag
Property

```luau
ZeroLiftDrag: number
```

ZeroLiftDrag is a wing's drag coefficient when it makes no lift.

**Default** `0.02`

## Atmosphere

### BackgroundColor
Property

```luau
BackgroundColor: vector
```

BackgroundColor is the sRGB color behind everything when the Environment has no `AtmosphereSky`, `PanoramaSky` or `SixSidedSky`; the Default below is that color. On a user interface element it is the fill color of the element's background, which the `Panel` component stores, and it starts at `Vector3.new(0.64, 0.64, 0.66)`.

**Default** `Vector3.new(0.25, 0.29, 0.38)`

### BackgroundEnergyMultiplier
Property

```luau
BackgroundEnergyMultiplier: number
```

BackgroundEnergyMultiplier is the brightness, from 0 to 16, of the background color and of panorama and six-sided skies. The atmosphere sky ignores it.

**Default** `1`

### Panorama
Property

```luau
Panorama: string
```

Panorama is the asset id of a sky texture: a 2:1 equirectangular panorama or a cube texture. `"0"`, or a texture that fails to load, shows [BackgroundColor](#BackgroundColor). `AtmosphereSky` draws instead when the entity has it.

**Default** `"0"`

### PanoramaEnergyMultiplier
Property

```luau
PanoramaEnergyMultiplier: number
```

PanoramaEnergyMultiplier is the brightness of a panorama sky, from 0 to 128, multiplied by [BackgroundEnergyMultiplier](#BackgroundEnergyMultiplier).

**Default** `1`

### PanoramaRotation
Property

```luau
PanoramaRotation: number
```

PanoramaRotation turns a panorama sky around the horizon, in degrees from 0 to 360.

**Default** `0`

### SkyboxBk
Property

```luau
SkyboxBk: string
```

SkyboxBk is the asset id of the back face (+Z) of a six-sided sky. If every face is `"0"` or any face fails to load, the sky shows [BackgroundColor](#BackgroundColor). `AtmosphereSky` and `PanoramaSky` draw instead when the entity has either.

**Default** `"0"`

### SkyboxDn
Property

```luau
SkyboxDn: string
```

SkyboxDn is the asset id of the bottom face (-Y) of a six-sided sky.

**Default** `"0"`

### SkyboxEnergyMultiplier
Property

```luau
SkyboxEnergyMultiplier: number
```

SkyboxEnergyMultiplier is the brightness of a six-sided sky, from 0 to 128, multiplied by [BackgroundEnergyMultiplier](#BackgroundEnergyMultiplier).

**Default** `1`

### SkyboxFt
Property

```luau
SkyboxFt: string
```

SkyboxFt is the asset id of the front face (-Z) of a six-sided sky.

**Default** `"0"`

### SkyboxLf
Property

```luau
SkyboxLf: string
```

SkyboxLf is the asset id of the left face (-X) of a six-sided sky.

**Default** `"0"`

### SkyboxRotation
Property

```luau
SkyboxRotation: number
```

SkyboxRotation turns a six-sided sky around the horizon, in degrees from 0 to 360.

**Default** `0`

### SkyboxRt
Property

```luau
SkyboxRt: string
```

SkyboxRt is the asset id of the right face (+X) of a six-sided sky.

**Default** `"0"`

### SkyboxUp
Property

```luau
SkyboxUp: string
```

SkyboxUp is the asset id of the top face (+Y) of a six-sided sky.

**Default** `"0"`

## Billboard

### BillboardColor
Property

```luau
BillboardColor: vector
```

BillboardColor is the text color of the camera-facing 3D billboard label.

**Default** `Vector3.new(1, 1, 1)`

### BillboardMaxDistance
Property

```luau
BillboardMaxDistance: number
```

BillboardMaxDistance is how far from the camera, in world units, the billboard text shows; it fades out near this distance. 0 shows it at any distance.

**Default** `0`

### BillboardOffset
Property

```luau
BillboardOffset: vector
```

BillboardOffset is the center of the billboard text, in world units from the entity's position.

**Default** `Vector3.new(0, 0, 0)`

### BillboardOnTop
Property

```luau
BillboardOnTop: boolean
```

BillboardOnTop, when true, draws the billboard text in front of everything.

**Default** `false`

### BillboardScreenSize
Property

```luau
BillboardScreenSize: number
```

BillboardScreenSize is the part of the text height in screen points, the same at any distance. It adds to [BillboardWorldSize](#BillboardWorldSize).

**Default** `20`

### BillboardText
Property

```luau
BillboardText: string
```

BillboardText is the text of the camera-facing 3D billboard label. An empty string hides the label.

**Default** `""`

### BillboardViewerDistance
Property

```luau
BillboardViewerDistance: number
```

BillboardViewerDistance is how far from the viewer's character, in world units, the billboard text shows; it fades out over the last 30% of the range. With no character, the camera is the viewer. 0 shows it at any distance.

**Default** `0`Errors (1)

| Error | When |
| --- | --- |
| `'BillboardViewerDistance' is client-only; only client scripts may call it` | Called from a server script. |

### BillboardWorldSize
Property

```luau
BillboardWorldSize: number
```

BillboardWorldSize is the part of the text height in world units, which looks smaller farther away. It adds to [BillboardScreenSize](#BillboardScreenSize).

**Default** `0`

## Border

### BorderColor
Property

```luau
BorderColor: vector
```

BorderColor is the color of the border around the element.

**Default** `Vector3.new(0, 0, 0)`

### BorderFocusOnly
Property

```luau
BorderFocusOnly: boolean
```

BorderFocusOnly, when true, draws the border only while a text box on or inside the element is typed in or is `Input.Selected`. That text box then draws no selection ring, so a search field shows one outline around the whole field.

**Default** `false`

### BorderSizePixel
Property

```luau
BorderSizePixel: number
```

BorderSizePixel is the width in pixels of the border, drawn inside the element's edges; 0 draws none.

**Default** `1`

### BorderTransparency
Property

```luau
BorderTransparency: number
```

BorderTransparency is the transparency of the border, from 0 (opaque) to 1 (invisible).

**Default** `0`

## CharacterAnimation

### AutoLocomotion
Property

```luau
AutoLocomotion: boolean
```

AutoLocomotion plays the character's walk, idle and jump animations from how it moves. It needs [CharacterAnimation](#CharacterAnimation).

**Default** `false`

### CharacterAnimation
Property

```luau
CharacterAnimation: boolean
```

CharacterAnimation animates the body parts under the character root. A part without `BodyPart` is not animated: it moves with the torso and never collides with it.

Without `CharacterAnimation`, each limb keeps the offset on the torso that Studio's move and rotate tools gave it, so a place can pose a character without a script. Turning it off in play leaves the limbs in their last pose.

**Default** `false`

### RootMotion
Property

```luau
RootMotion: boolean
```

RootMotion adds the root bone's movement in the playing clips to the character's horizontal velocity each frame. It needs [Character](../Character/).

**Default** `false`

## CharacterRig

### CharacterRig
Property

```luau
CharacterRig: boolean
```

CharacterRig gives the limbs physics bodies that follow the torso and the animation. It needs [CharacterPhysics](#CharacterPhysics). The limbs collide only in the `"Ragdoll"`, `"FallingDown"` and `"Dead"` states.

**Default** `false`

## Climbable

### Climbable
Property

```luau
Climbable: boolean
```

Climbable makes characters that walk into the part climb it, as on a ladder. A character climbs a moving ladder as if the ladder stood still and rides along when it holds still.

**Default** `false`

## CollisionGroup

### CollisionGroup
Property

```luau
CollisionGroup: string
```

CollisionGroup is the name of the collision group that decides what this part collides with. A group must be registered with [Physics.RegisterCollisionGroup](../Physics/#RegisterCollisionGroup) before a part can join it.

**Default** `"Default"`

> **Effects**

- On a character, every limb joins the group too.
- A character follows its group's collision rules for walking, standing, stepping, climbing and swimming; when a rule against a part's group is false, the character walks and falls through that part.
- `"CharacterNoCollide"` collides with `"Default"` by default, so characters in `"CharacterNoCollide"` stand on `"Default"` floors unless a script disables that rule.
- A part parented under a character never collides with that character, and the character never stands on it.

> **Example**

```luau
-- Server script in a floor part: ghost crates fall through it.
if self.Body then self.Body.Motion = "Static" end
Physics.RegisterCollisionGroup("Ghost")
Physics.SetCollides("Ghost", "Default", false)

local crate = World.Spawn({ Shape = "Box" })
crate.CollisionGroup = "Ghost"
crate.Position = Vector3.new(0, 10, 0)
crate.Parent = World
task.wait(2)
local pos = crate.Position
print(pos ~= nil and pos.Y < 0) -- prints true
```

## Color

### Color
Property

```luau
Color: Color
```

Color tints the part's base color, its mesh texture, or a decal's image. `Color.White` leaves the texture as it is and `Color.Black` makes it black.

**Default** `Color.Black`

> **Effects**

- Any write, black included, turns a mesh with a texture id such as [Albedo](#Albedo) into a clothing layer: the mesh file's textures are not used, and [Underlay](#Underlay), then `Albedo`, blend over `Color`.

### Transparency
Property

```luau
Transparency: number
```

Transparency is how see-through the surface is, from 0 (solid) to 1 (invisible). It does not change collisions or raycasts.

**Default** `0`

## ConsolePrompt

### ConsolePrompt
Property

```luau
ConsolePrompt: boolean
```

ConsolePrompt, when true, makes this element the developer console command input.

**Default** `false`

### ConsoleRowLine
Property

```luau
ConsoleRowLine: boolean
```

ConsoleRowLine, when true, makes this element show the text of a developer console message.

**Default** `false`

### ConsoleRowPrefix
Property

```luau
ConsoleRowPrefix: boolean
```

ConsoleRowPrefix, when true, makes this element show the time or source of a developer console message.

**Default** `false`

## Decal

### Layer
Property

```luau
Layer: number
```

Layer orders decals on the same face of a part, from -128 to 127. A higher layer draws in front, but every layer at -1 or below draws as -1, and every layer at 2 or above as 2.

**Default** `0`

### Side
Property

```luau
Side: Face
```

Side is the face of the parent part that a decal shows on: `"Right"` (+X), `"Top"` (+Y), `"Back"` (+Z), `"Left"` (-X), `"Bottom"` (-Y) or `"Front"` (-Z). A parent with a mesh places the decal by the mesh's UVs.

**Default** `"Front"`

### Texture
Property

```luau
Texture: string | DynamicImage | Entity
```

Texture is the asset id of the image a decal shows. `"0"` draws nothing. `Color` tints the image and `Transparency` fades it.

**Default** `"0"`

> **Example**

```luau
-- Server script in a part: put a sign on its top face.
local sign = World.Spawn({ Decal = { Texture = "123456789", Side = "Top" } })
sign.Parent = self
```

## DirectionalLight

### DirectionalColor
Property

```luau
DirectionalColor: Color
```

DirectionalColor is the color tint of the sunlight. The light shines along the entity's `Rotation`; only the first directional light in the world lights the scene.

**Default** `Color.White`

### DirectionalEnergy
Property

```luau
DirectionalEnergy: number
```

DirectionalEnergy is the brightness of the sunlight, from 0 to 20. At 0 surfaces get only ambient light.

**Default** `1`

### DirectionalShadowFill
Property

```luau
DirectionalShadowFill: number
```

DirectionalShadowFill is the share of diffuse sunlight that still reaches surfaces in the sun's shadow. 0 leaves shadows dark, and 1 lights them fully except for the sun's highlight.

**Default** `100/255`

### DirectionalShadowMode
Property

```luau
DirectionalShadowMode: "None" | "Hard"
```

DirectionalShadowMode is whether the sun casts shadows: `"None"` casts none, and `"Hard"` casts sharp-edged shadows out to [MaxDistance](#MaxDistance) from the camera.

**Default** `"Hard"`

### MaxDistance
Property

```luau
MaxDistance: number
```

MaxDistance is how far from the camera, in units, the sun casts shadows.

**Default** `500`

## DisplayName

### DisplayName
Property

```luau
DisplayName: string
```

DisplayName is the name on the character's nametag and in the player list.

**Default** `""`

## Image

### DisabledImage
Property

```luau
DisabledImage: string | DynamicImage | Entity
```

DisabledImage is the asset id of the image shown in place of `Image` while the element or any ancestor is disabled. `"0"` keeps `Image`.

**Default** `"0"`

### HoverImage
Property

```luau
HoverImage: string | DynamicImage | Entity
```

HoverImage is the asset id of the image shown in place of `Image` while the pointer is over the element and not pressing it. `"0"` keeps `Image`.

**Default** `"0"`

### Image
Property

```luau
Image: string | DynamicImage | Entity
```

Image is the asset id of the image drawn over the element's box. `"0"` draws none.

**Default** `"0"`

### ImageColor
Property

```luau
ImageColor: vector
```

ImageColor tints the image: each pixel is multiplied by this color.

**Default** `Vector3.new(1, 1, 1)`

### ImageRectOffset
Property

```luau
ImageRectOffset: Vector2 | vector
```

ImageRectOffset is the top-left corner, in texture pixels, of the region of the texture the image shows. With [ImageRectSize](#ImageRectSize) it picks one sprite of a sprite sheet.

**Default** `Vector2.new(0, 0)`

### ImageRectSize
Property

```luau
ImageRectSize: Vector2 | vector
```

ImageRectSize is the size, in texture pixels, of the region of the texture the image shows. A zero side shows the whole texture.

**Default** `Vector2.new(0, 0)`

### ImageRotation
Property

```luau
ImageRotation: number
```

ImageRotation turns the image clockwise by this many degrees about the element's center. Layout, clicks and children do not turn.

**Default** `0`

### ImageTransparency
Property

```luau
ImageTransparency: number
```

ImageTransparency is the transparency of the image, from 0 (opaque) to 1 (invisible).

**Default** `0`

### PressedImage
Property

```luau
PressedImage: string | DynamicImage | Entity
```

PressedImage is the asset id of the image shown in place of `Image` while the button is held down. `"0"` keeps `Image`.

**Default** `"0"`

### ResampleMode
Property

```luau
ResampleMode: string
```

ResampleMode is how image pixels are sampled when the image draws larger or smaller than the texture: `"Default"` blends neighbors, and `"Pixelated"` keeps the square pixels of pixel art.

**Default** `"Default"`

### ScaleType
Property

```luau
ScaleType: ImageScaleMode
```

ScaleType is how the image fills an element of a different size. `"Stretch"` scales it to the element, `"Slice"` keeps the corners at their size (see [SliceCenter](#SliceCenter)), `"Tile"` repeats it at [TileSize](#TileSize), `"Fit"` fits it inside, and `"Crop"` covers the element and cuts the overflow.

**Default** `"Stretch"`

### SliceCenter
Property

```luau
SliceCenter: Insets
```

SliceCenter is the stretching middle of a `"Slice"` image, in image pixels. The pixels outside `Left`, `Top`, `Right`, and `Bottom` are corners and edges that keep their size.

**Default** `Insets.Zero`

### SliceScale
Property

```luau
SliceScale: number
```

SliceScale is the size of a `"Slice"` image's corners and edges as a multiple of their image size.

**Default** `1`

### TileSize
Property

```luau
TileSize: UIVector
```

TileSize is the size of one tile of a `"Tile"` image: the scale is a fraction of the element's size and the offset is pixels. A zero side draws one tile across that side.

**Default** `UIVector.fromScale(1, 1)`

## InputBinding

### Direction
Property

```luau
Direction: string
```

At API 58 `Direction` is replaced by the per-direction lists `Up`, `Down`, `Left`, `Right`, `Inputs`, `Negative`, and `Stick` on `InputBinding` (up to 16 entries total across those fields on one binding).

### Down
Property

```luau
Down: string
```

Down is a list of `InputName` values (`InputBinding.Down`, `{}` by default) that add `-1` on Y to an `"Axis2"` action while held.

### Input
Property

```luau
Input: string
```

At API 58 `Input` is replaced by `InputBinding.Inputs` (a list of `InputName` values for `"Button"` or positive `"Axis1"`), `InputBinding.Negative` (negative `"Axis1"`), and `InputBinding.Stick` (`"LeftStick"` or `"RightStick"` for `"Axis2"`).

### KeyCode
Property

```luau
KeyCode: string
```

At API 58 `KeyCode` is replaced by `InputBinding.Inputs` (for `"Button"` and `"Axis1"`) and `InputBinding.Stick` (for `"Axis2"` thumbsticks).

### Keybind
Property

```luau
Keybind: string
```

Keybind follows a [`Settings.Keybind`](../Settings/#Keybind) player action (such as `"Jump"` or `"PlayerList"`) on a `"Button"` action so the player's rebinds apply automatically, or `nil` by default for none.

> **Example**

```luau
-- Client script: react to the player's Player List keybind.
local keys = World.Spawn({ InputContext = { Priority = 1000 } })
local toggle = World.Spawn({
    InputAction = { Kind = "Button" },
    InputBinding = { Keybind = "PlayerList" },
})
toggle.Parent = keys

toggle:On(Component.InputAction.Pressed, function()
    print("toggle the player list")
end)
```

### Left
Property

```luau
Left: string
```

Left is a list of `InputName` values (`InputBinding.Left`, `{}` by default) that add `-1` on X to an `"Axis2"` action while held.

### Right
Property

```luau
Right: string
```

Right is a list of `InputName` values (`InputBinding.Right`, `{}` by default) that add `+1` on X to an `"Axis2"` action while held.

### UIButton
Property

```luau
UIButton: Entity?
```

UIButton is a UI button entity that presses a `"Button"` action while held or tapped, or a thumbstick button whose deflection drives an `"Axis2"` action; `nil` binds no button.

**Default** `nil`

### Up
Property

```luau
Up: string
```

Up is a list of `InputName` values (`InputBinding.Up`, `{}` by default) that add `+1` on Y to an `"Axis2"` action while held. The action sums its bindings and clamps length to `1`, so W and D together read `(0.707, 0.707)`.

> **Example**

```luau
-- Client script: steer with WASD, arrow keys, or the left thumbstick.
local gameplay = World.Spawn({ InputContext = { Priority = 1000 } })
local steer = World.Spawn({
    InputAction = { Kind = "Axis2" },
    InputBinding = {
        Up = { "W", "ArrowUp" },
        Down = { "S", "ArrowDown" },
        Left = { "A", "ArrowLeft" },
        Right = { "D", "ArrowRight" },
        Stick = "LeftStick",
    },
})
steer.Parent = gameplay

function Update(dt: number)
    local action = steer.InputAction
    if action then
        local dir = action:GetVector()
        if dir.Magnitude > 0 then
            print(dir.X, dir.Y)
        end
    end
end
```

## InputContext

### Enabled
Property

```luau
Enabled: boolean
```

Enabled is whether this `InputContext` receives input. Turning off a context releases every held action under it. A client can override `Enabled` locally with `Override`.

**Default** `true`

### Priority
Property

```luau
Priority: number
```

Priority is the order in which `InputContext` entities receive input, highest first. Contexts with the same priority all receive the input.

**Default** `1000`

### SelectionScope
Property

```luau
SelectionScope: Entity?
```

SelectionScope is the UI element within which an `InputContext` is active: the context receives input only while [`Input.Selected`](../Input/#Selected) is that element or inside it, or everywhere when `nil`. A scoped context receives input before every unscoped one, whatever their `Priority`.

**Default** `nil`

> **Effects**

- An inner `SelectionGroup` stops the scope, so a popup that has the selection turns off the keys of the list it opens from.
- With `Sink`, the inputs its actions bind go to those actions instead of moving or activating the selection or opening the menu.

### Sink
Property

```luau
Sink: boolean
```

Sink stops the inputs and UI buttons of an `InputContext`'s enabled actions from reaching lower-priority contexts, built-in character controls, and `Input.IsDown`, `WasPressed`, `WasReleased`, `GetHeld`, `Pressed`, and `Released`.

**Default** `false`

> **Effects**

- When a context stops sinking a held key, the key reaches character controls and `"Axis1"` / `"Axis2"` actions without a new press, so a player holding W keeps walking. A `"Button"` action starts only on a new press.
- While the escape menu is open, an enabled context with `Sink` still hides its inputs from built-in character controls.

> **Example**

```luau
-- Client script: Space fires a jetpack instead of jumping.
local jetpack = World.Spawn({ InputContext = { Sink = true } })
local thrust = World.Spawn({
    InputAction = { Kind = "Button" },
    InputBinding = { Inputs = { "Space" } },
})
thrust.Parent = jetpack

thrust:On(Component.InputAction.Pressed, function()
    print("thrust")
end)
```

## Lifetime

### Remaining
Property

```luau
Remaining: number
```

Remaining is how many seconds are left before this entity and everything under it are destroyed. A client counts down only entities it made.

**Default** `0`

> **Example**

```luau
-- Server script: make a brick that disappears after 5 seconds.
local brick = World.Spawn({ Shape = "Box", Lifetime = 5 })
```

## Light

### InnerAngle
Property

```luau
InnerAngle: number
```

InnerAngle is the half-angle, in radians from 0 to 1.57, of the fully lit center of a spotlight. Between `InnerAngle` and [OuterAngle](#OuterAngle) the light fades to nothing.

**Default** `0.35`

### Intensity
Property

```luau
Intensity: number
```

Intensity is the brightness of a point light or spotlight, from 0 to 1000, multiplied by [LightColor](#LightColor).

**Default** `75`

### LightColor
Property

```luau
LightColor: vector
```

LightColor is the sRGB color of a point light or spotlight.

**Default** `Vector3.new(1, 1, 1)`

### LightShadowOff
Property

```luau
LightShadowOff: boolean
```

LightShadowOff, when true, stops a point light or spotlight from casting shadows. At most 4 point lights and 8 spotlights cast shadows in a frame; the others light without them.

**Default** `false`

### OuterAngle
Property

```luau
OuterAngle: number
```

OuterAngle is the half-angle, in radians from 0 to 1.57, of a spotlight's cone, which points along the entity's -Y axis.

**Default** `0.5`

> **Example**

```luau
-- Server script in a part: a warm spotlight that points down.
local light = self:Add(Component.Light)
light.LightColor = Color.new(1, 0.8, 0.5)
self:Add(Component.SpotCone).OuterAngle = math.rad(30)
```

### Range
Property

```luau
Range: number
```

Range is how far, in units from 0 to 1000, a point light or spotlight reaches. The light fades to nothing at `Range`.

**Default** `100`

## LocalSpin

### LocalSpin
Property

```luau
LocalSpin: vector
```

LocalSpin is the angular velocity in radians per second of an assembly member around its parent part, in that parent's frame. The server turns the member every physics step and clients turn it from the rate, so a fan or wheel spins smoothly. If a script writes the rotation every step instead, the part looks slower or reversed on clients above 1800 rpm.

**Default** `Vector3.new(0, 0, 0)`

> **Example**

```luau
-- Server script in a fan blade inside an assembly Model.
self.LocalSpin = Vector3.new(0, 2 * math.pi, 0) -- one turn per second
```

## Locomotion

### AirAccelerate
Property

```luau
AirAccelerate: number
```

AirAccelerate is how fast the character speeds up in the air toward the movement keys, in multiples of `WalkSpeed` per second. Turning while strafing keeps adding speed.

**Default** `12`

### AirMaxWishSpeed
Property

```luau
AirMaxWishSpeed: number
```

AirMaxWishSpeed is the speed, in units/s, at which holding the movement keys in a straight line in the air stops adding speed. Strafing still builds speed past it.

**Default** `1.92`

### AutoRotate
Property

```luau
AutoRotate: boolean
```

AutoRotate turns the character to face the direction it walks. Shift lock turns it toward the camera direction instead.

**Default** `false`

### CharacterPhysics
Property

```luau
CharacterPhysics: boolean
```

CharacterPhysics gives the character root a physics body so the character moves under physics. The character controller also needs `Locomotion`; without it the entity is an ordinary physics body. The built-in character's torso is its `"Torso"` child, so `World.Query(Component.BodyPart)` lists that child and not the character root.

**Default** `false`

> **Example**

```luau
-- Server script: make a block that walks like a character.
local mob = World.Spawn({
    Shape = "Box",
    Size = Vector3.new(2, 3, 2),
    CharacterPhysics = true,
    Locomotion = { WalkSpeed = 8 },
})
mob:Add(Component.Character)
```

### CharacterSurfaceAlign
Property

```luau
CharacterSurfaceAlign: boolean
```

CharacterSurfaceAlign turns [UpDirection](#UpDirection) toward the normal of the floor the character stands on, so it can walk up walls. It needs [GravityVector](#GravityVector).

**Default** `false`

### GravityVector
Property

```luau
GravityVector: vector
```

GravityVector is the acceleration in units/s² that replaces world [Gravity](../World/#Gravity) for this character.

**Default** `Vector3.new(0, -196.2, 0)`

### HipHeight
Property

```luau
HipHeight: number
```

HipHeight is how high, in units, the bottom of the torso stands above the ground.

**Default** `2`

### JumpPower
Property

```luau
JumpPower: number
```

JumpPower is the speed, in units/s, a jump from the ground gives the character along `UpDirection`.

**Default** `50`

### JumpPowerScale
Property

```luau
JumpPowerScale: number
```

JumpPowerScale multiplies [JumpPower](#JumpPower) for jumps in the air.

**Default** `1`

### MaxJumps
Property

```luau
MaxJumps: number
```

MaxJumps is how many times the character can jump in the air before it lands, 0 to 255. At `0`, the character jumps only from the ground; setting `MaxJumps` to `1` enables a double jump (`1 + MaxJumps` total jumps).

**Default** `0`

### MaxSlopeAngle
Property

```luau
MaxSlopeAngle: number
```

MaxSlopeAngle is the steepest slope, in degrees, the character walks on. On steeper ground it cannot jump and, by default, slides down.

**Default** `89`

### NoContactFriction
Property

```luau
NoContactFriction: boolean
```

NoContactFriction makes the character's colliders slide with no friction.

**Default** `false`

### UpDirection
Property

```luau
UpDirection: vector
```

UpDirection is the direction the character stands along. Floor checks, jumps and the force that keeps it upright follow it.

**Default** `Vector3.new(0, 1, 0)`

### WalkSpeed
Property

```luau
WalkSpeed: number
```

WalkSpeed is how fast the character walks, in units/s.

**Default** `16`

## Mesh

### Mesh
Property

```luau
Mesh: string
```

Mesh is the asset id of a 3D model drawn at the part's `Size` in place of its [Type](#Type) shape. `"0"` draws the shape.

**Default** `"0"`

## Panel

### BackgroundTransparency
Property

```luau
BackgroundTransparency: number
```

BackgroundTransparency is the transparency of the element's background, from 0 (opaque) to 1 (invisible).

**Default** `0`

### CornerRadii
Property

```luau
CornerRadii: Insets
```

CornerRadii is the radius in pixels of each corner of the background: `Left` and `Top` are top-left and top-right, and `Right` and `Bottom` are bottom-right and bottom-left. When all four are 0, [CornerRadius](#CornerRadius) applies.

**Default** `Insets.Zero`

### CornerRadius
Property

```luau
CornerRadius: number
```

CornerRadius is the radius in pixels of the corners of the background and border, never more than half the element's width or height.

**Default** `0`

## PbrMaterial

### Albedo
Property

```luau
Albedo: string | DynamicImage | Entity
```

Albedo is the asset id of the texture that gives a mesh its base colors, along the mesh's UV coordinates. `"0"` shows the part's `Color` or its material's textures.

**Default** `"0"`

### Emissive
Property

```luau
Emissive: string | DynamicImage
```

Emissive is the asset id of a texture that makes parts of a mesh glow in any light; black gives no glow. `"0"` means none.

**Default** `"0"`

### MetallicRoughness
Property

```luau
MetallicRoughness: string | DynamicImage
```

MetallicRoughness is the asset id of a texture whose blue channel sets metalness and green channel sets roughness. Metalness 1 looks like bare metal; low roughness is shiny and high roughness is matte. `"0"` uses the material's own settings.

**Default** `"0"`

### Normal
Property

```luau
Normal: string | DynamicImage
```

Normal is the asset id of a tangent-space normal map, with green pointing up the image as in glTF, so bumps and grooves show without more polygons. `"0"` lights the mesh by its own faces.

**Default** `"0"`

### Occlusion
Property

```luau
Occlusion: string | DynamicImage
```

Occlusion is the asset id of an ambient occlusion texture. Its red channel darkens the ambient light and the shadow fill in creases; local lights are not affected. `"0"` means none.

**Default** `"0"`

### Underlay
Property

```luau
Underlay: string | DynamicImage
```

Underlay is the asset id of a second texture drawn under [Albedo](#Albedo) and over the surface color. It draws only when the entity has its own [Color](#Color), is a character part with a body color, or has a mesh file that colors the sub-mesh. `"0"` means none.

**Default** `"0"`

## Popup

### Options
Property

```luau
Options: string
```

Options is the choices of a dropdown, separated by commas. The chosen entry is the one at [SelectedIndex](../Entity/#SelectedIndex).

**Default** `""`

### Popup
Property

```luau
Popup: boolean
```

Popup, when true, closes the popup when the player clicks outside it.

**Default** `false`

### PopupOpen
Property

```luau
PopupOpen: boolean
```

PopupOpen, when true, shows the popup panel above the rest of the interface.

**Default** `false`

## Position

### LocalPosition
Property

```luau
LocalPosition: Vector3
```

LocalPosition is the offset of the entity from its nearest positioned ancestor, in units. Without a positioned ancestor, it is the last value written, or (0, 0, 0), and a write does not move the entity.

**Default** `Vector3.new(0, 0, 0)`

> **Example**

```luau
-- Server script in a part.
local lamp = World.Spawn({ Shape = "Box" })
lamp.Parent = self
lamp.LocalPosition = Vector3.new(0, 3, 0)

self.Position = Vector3.new(10, 0, 0)
local pos = lamp.Position
if pos then
    print(pos.Y) -- prints 3
end
```

### LocalRotation
Property

```luau
LocalRotation: Rotation
```

LocalRotation is the rotation of the entity relative to its nearest positioned ancestor. Without a positioned ancestor, it is the last value written, or `Rotation.Identity`, and a write does not turn the entity.

**Default** `Rotation.Identity`

> **Example**

```luau
-- Server script in a part.
local arm = World.Spawn({ Shape = "Box" })
arm.Parent = self
self.Rotation = Rotation.fromEuler(Vector3.new(0, 90, 0))
arm.LocalRotation = Rotation.fromEuler(Vector3.new(0, 45, 0))
local rot = arm.Rotation
if rot then
    print(math.round(rot:ToEuler().Y)) -- prints 135
end
```

### Position
Property

```luau
Position: vector
```

Position is the position of the entity in the world, in units. Descendants move with it. On a user interface element, `Position` is a `UIVector` that places the element in its parent; read it typed through `Box`.

**Default** `Vector3.new(0, 0, 0)`

> **Example**

```luau
-- Server script in a part with a light above it.
if self.Body then self.Body.Motion = "Static" end
local light = World.Spawn({ Shape = "Box" })
if light.Body then light.Body.Motion = "Static" end
light.Parent = self
light.Position = Vector3.new(0, 3, 0)

self.Position = Vector3.new(10, 0, 0)
local pos = light.Position
if pos then
    print(pos.X) -- prints 10
end
```

### Size
Property

```luau
Size: vector
```

Size is the size of the entity along its local axes in units: (width, height, depth). On a user interface element, `Size` is a `UIVector` relative to its parent; read it typed through `Box`.

**Default** `Vector3.new(0, 0, 0)`

## ProgressBar

### Progress
Property

```luau
Progress: number
```

Progress is how full the progress bar is, from 0 to 1, drawn clamped to that range.

**Default** `0`

### ProgressColor
Property

```luau
ProgressColor: vector
```

ProgressColor is the color of a progress bar's fill.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### ProgressTrackColor
Property

```luau
ProgressTrackColor: vector
```

ProgressTrackColor is the color of the track behind a progress bar's fill.

**Default** `Vector3.new(1, 1, 1)`

### ProgressTrackTransparency
Property

```luau
ProgressTrackTransparency: number
```

ProgressTrackTransparency is the transparency of the track behind a progress bar's fill.

**Default** `0.94`Errors (1)

| Error | When |
| --- | --- |
| `'ProgressTrackTransparency' is client-only; only client scripts may call it` | Called from a server script. |

### ProgressTransparency
Property

```luau
ProgressTransparency: number
```

ProgressTransparency is the transparency of a progress bar's fill.

**Default** `0`

### BusyColor
Property

```luau
BusyColor: vector
```

BusyColor is the color of the moving segment of a busy progress bar, one that shows work with no known end.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### BusySpeed
Property

```luau
BusySpeed: number
```

BusySpeed is how many times a second a busy progress bar sweeps. Positive values sweep left to right, negative values sweep right to left, and 0 stops it.

**Default** `1`

### BusyTransparency
Property

```luau
BusyTransparency: number
```

BusyTransparency is the transparency of the moving segment of a busy progress bar.

**Default** `0`

### BusyWidth
Property

```luau
BusyWidth: number
```

BusyWidth is the width of the moving segment as a fraction of the bar's width, drawn clamped to 0 to 1.

**Default** `0.2`

## Rotation

### PivotPoint
Property

```luau
PivotPoint: Vector2 | vector
```

PivotPoint is the point the element turns and scales about, as a fraction of its size: `0, 0` is the top-left corner and `1, 1` the bottom-right. It applies to [Rotation](#Rotation) and [Scale](#Scale) and moves nothing by itself.

**Default** `Vector2.new(0.5, 0.5)`

### Rotation
Property

```luau
Rotation: Rotation
```

Rotation turns the element and everything under it clockwise by this many degrees about its [PivotPoint](#PivotPoint), after layout, so the box keeps its place in a list.

**Default** `Rotation.Identity`

### Scale
Property

```luau
Scale: Vector2 | vector
```

Scale scales the element and everything under it by this X and Y factor about its [PivotPoint](#PivotPoint), after layout, so siblings in a list do not move. A negative axis mirrors the element, and 0 on either axis hides it from drawing and the pointer.

**Default** `Vector2.new(1, 1)`Errors (1)

| Error | When |
| --- | --- |
| `'Scale' is client-only; only client scripts may call it` | Called from a server script. |

## ScrollFrame

### CanvasPosition
Property

```luau
CanvasPosition: vector
```

CanvasPosition is the vertical scroll offset of a scrolling frame in pixels, as `(0, Y)`. Writing it scrolls the frame, and a `ScrollFollowing` frame then stops following until the player scrolls back to the end.

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local pane = World.Spawn({
    Box = {},
    Panel = {},
    ScrollFrame = { CanvasSize = UIVector.fromPoints(0, 1000) },
})
pane.Parent = screen

-- Back to the top after swapping pages.
local sf = pane.ScrollFrame
if sf then
    sf.CanvasPosition = Vector2.new(0, 0)
    print(sf.CanvasPosition.Y) -- prints 0
end
```

### CanvasSize
Property

```luau
CanvasSize: UIVector
```

CanvasSize is the size of the area a scrolling frame scrolls over. When the area is wider or taller than the frame, the frame scrolls that way.

**Default** `UIVector.Zero`

### ScrollBarThickness
Property

```luau
ScrollBarThickness: number
```

ScrollBarThickness is the width in pixels of the bar a scrolling frame draws while its canvas is taller than the frame. 0 draws none; the wheel and keys still scroll.

**Default** `4`

### ScrollFollowing
Property

```luau
ScrollFollowing: boolean
```

ScrollFollowing, when true, keeps the frame scrolled to the bottom as children are added or the scroll area grows.

**Default** `false`

## Shape

### Type
Property

```luau
Type: ShapeKind | string
```

Type is the basic shape of a part, used for drawing, raycasts and its default collider: `"Box"`, `"Sphere"`, `"Cylinder"` (along Y), `"Cone"` (pointing +Y) or `"Wedge"` (sloping along -Z), scaled by `Size`. A part with a `Mesh` draws the mesh instead. On an `InputAction`, Type is `"Bool"` or `"Direction2D"`.

**Default** `"Box"`

> **Example**

```luau
-- Server script in a part: drop a ball above it.
local ball = World.Spawn({ Shape = "Sphere" })
ball.Size = Vector3.new(2, 2, 2)
local pos = self.Position
if pos then
    ball.Position = pos + Vector3.new(0, 5, 0)
end
ball.Parent = World
```

### RenderDisabled
Property

```luau
RenderDisabled: boolean
```

RenderDisabled, when true, hides the entity and everything under it in every camera and in shadows. Parts, decals, particles, SurfaceViews, `Handles` and the canvases of `SurfaceCanvas` and `BillboardCanvas` stop drawing, and lights go out. A `BillboardCanvas` whose `Target` is hidden stops drawing too, wherever the `BillboardCanvas` is. Physics, raycasts, sound and replication still work. Each descendant keeps its own value, so one that has RenderDisabled itself stays hidden when its ancestor shows again. A particle emitter that shows again starts over: its old particles are gone and its `ParticleSpawnOnce` burst fires a second time.

Setting [Visible](../Entity/#Visible) to false sets RenderDisabled, except on a UI element, `SurfaceCanvas`, `BillboardCanvas` or `Handles`, where it sets UIHidden instead.

**Default** `false`

> **Example**

```luau
-- Server script in a part: hide the part and everything under it for 2 seconds.
self.Visible = false
task.wait(2)
self.Visible = true
```

### ShadowOff
Property

```luau
ShadowOff: boolean
```

ShadowOff, when true, stops the entity from casting shadows. It still receives shadows.

**Default** `false`

## SoundAttenuation

### Bus
Property

```luau
Bus: SoundBus
```

Bus is the mix bus the sound plays through: `"Master"`, `"Music"`, `"SFX"` or `"UI"`. The sound plays at `Volume * bus volume * Master volume`, and on `"Master"` the Master volume counts once.

**Default** `"Master"`

### ConeInnerAngle
Property

```luau
ConeInnerAngle: number
```

ConeInnerAngle is the full angle, in degrees, of the cone in which the sound plays at full volume. The cone points out of the entity's Front face (-Z) and turns with it. At 360 the sound is the same in every direction.

**Default** `360`

### ConeOuterAngle
Property

```luau
ConeOuterAngle: number
```

ConeOuterAngle is the full angle, in degrees, of the cone outside which the sound plays at [ConeOuterGain](#ConeOuterGain). Between [ConeInnerAngle](#ConeInnerAngle) and this angle, the volume drops linearly.

**Default** `360`

### ConeOuterGain
Property

```luau
ConeOuterGain: number
```

ConeOuterGain is the volume multiplier outside [ConeOuterAngle](#ConeOuterAngle). 0 silences the sound there.

**Default** `0`

### MaxPolyphony
Property

```luau
MaxPolyphony: number
```

MaxPolyphony is the most copies of this sound that play at once, such as overlapping footsteps. When [Play](../Sound/#Play) would start one more, the oldest copy stops; at 1, [Play](../Sound/#Play) restarts the sound.

**Default** `1`

### RollOffMaxDistance
Property

```luau
RollOffMaxDistance: number
```

RollOffMaxDistance is the distance, in units, past which the sound cannot be heard.

**Default** `10000`

### RollOffMinDistance
Property

```luau
RollOffMinDistance: number
```

RollOffMinDistance is the distance, in units, within which the sound plays at full volume.

**Default** `10`

### RollOffScale
Property

```luau
RollOffScale: number
```

RollOffScale is how fast the sound gets quieter past [RollOffMinDistance](#RollOffMinDistance): the volume is multiplied by `min / (min + RollOffScale * (distance - min))`, where `min` is `RollOffMinDistance`. At 0 the sound keeps full volume out to [RollOffMaxDistance](#RollOffMaxDistance).

**Default** `1`

## Suspension

### CorneringStiffness
Property

```luau
CorneringStiffness: number
```

CorneringStiffness (`TirePatchConfig`) is the sideways grip a tire gains per radian of slip angle, as a multiple of its load. A stiffer tire reaches `PeakFriction`, and starts to slide, at a smaller angle.

**Default** `17.9`

### LongitudinalStiffness
Property

```luau
LongitudinalStiffness: number
```

LongitudinalStiffness (`TirePatchConfig`) is the forward grip a tire gains per unit of slip ratio, as a multiple of its load. A stiffer tire reaches `PeakFriction`, and starts to spin or lock, at less slip.

**Default** `19`

### PeakFriction
Property

```luau
PeakFriction: number
```

PeakFriction (`TirePatchConfig`) is the friction of a tire at its best slip. It mixes with the ground's friction like any part's friction.

**Default** `1`

### RollingResistance
Property

```luau
RollingResistance: number
```

RollingResistance (`TirePatchConfig`) is the torque against a tire's rolling, as a fraction of its load.

**Default** `0.015`

### SuspensionDamping
Property

```luau
SuspensionDamping: number
```

SuspensionDamping (`RaycastSuspension`) is the damping against suspension speed, as a multiple of the parent part's mass. At 0 the parent part keeps bouncing.

**Default** `0.83`

### SuspensionDirection
Property

```luau
SuspensionDirection: vector
```

SuspensionDirection (`RaycastSuspension`) is the direction the wheel drops from `SuspensionHardpoint`, in the parent part's frame. A zero vector turns the suspension off.

**Default** `Vector3.new(0, -1, 0)`

### SuspensionHardpoint
Property

```luau
SuspensionHardpoint: vector
```

SuspensionHardpoint (`RaycastSuspension`) is where the raycast suspension of a wheel part mounts on the wheel's parent part, in units in the parent's frame. A ray from this point finds the ground, and the spring pushes the parent upward at this point.

**Default** `Vector3.new(0, 0, 0)`

### SuspensionMaxLength
Property

```luau
SuspensionMaxLength: number
```

SuspensionMaxLength (`RaycastSuspension`) is the farthest the wheel hangs from `SuspensionHardpoint`, in units. Past it the wheel leaves the ground.

**Default** `7`

### SuspensionMinLength
Property

```luau
SuspensionMinLength: number
```

SuspensionMinLength (`RaycastSuspension`) is the shortest the suspension compresses to, in units. The spring pushes no harder past it.

**Default** `-1`

### SuspensionRestLength
Property

```luau
SuspensionRestLength: number
```

SuspensionRestLength (`RaycastSuspension`) is the distance in units from `SuspensionHardpoint` where the spring pushes with no force.

**Default** `3`

### SuspensionStiffness
Property

```luau
SuspensionStiffness: number
```

SuspensionStiffness (`RaycastSuspension`) is the spring force per unit of compression, as a multiple of the parent part's mass.

**Default** `5.88`

### SuspensionWheelRadius
Property

```luau
SuspensionWheelRadius: number
```

SuspensionWheelRadius (`RaycastSuspension`) is the radius of the wheel in units for the raycast suspension.

**Default** `10`

### WheelRadius
Property

```luau
WheelRadius: number
```

WheelRadius (`TirePatchConfig`) is the radius of a tire in units for the tire model. The tire rolls without slip when its spin times WheelRadius equals its ground speed.

**Default** `1`

## TimerAutostart

### TimerAutostart
Property

```luau
TimerAutostart: boolean
```

TimerAutostart starts the timer from `WaitTime` when the entity enters the world, then sets itself back to `false`.

**Default** `false`

### TimerOneShot
Property

```luau
TimerOneShot: boolean
```

TimerOneShot stops the timer after one countdown. Without it, the timer starts over each time it fires.

**Default** `false`

### TimerPaused
Property

```luau
TimerPaused: boolean
```

TimerPaused is `true` after `Timer:Pause()` and `false` after `Timer:Resume()`. On the server, setting it on an entity that has a timer does the same as calling those methods.

**Default** `false`

## UICheckbox

### BoxColor
Property

```luau
BoxColor: vector
```

BoxColor is the fill color of a checkbox's box.

**Default** `Vector3.new(1, 1, 1)`

### BoxTransparency
Property

```luau
BoxTransparency: number
```

BoxTransparency is the transparency of a checkbox's box, from 0 (opaque) to 1 (invisible).

**Default** `0.94`

### CheckColor
Property

```luau
CheckColor: vector
```

CheckColor is the color of a checkbox's check mark.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### CheckTransparency
Property

```luau
CheckTransparency: number
```

CheckTransparency is the transparency of the check mark, from 0 (opaque) to 1 (invisible).

**Default** `0`

### Checked
Property

```luau
Checked: boolean
```

Checked, when true, shows the checkbox's check mark. Clicking the checkbox flips it and fires `Activated`.

**Default** `false`

## UIColorButton

### SwatchColor
Property

```luau
SwatchColor: vector
```

SwatchColor is the color of a color swatch button.

**Default** `Vector3.new(1, 1, 1)`

### SwatchPreview
Property

```luau
SwatchPreview: string
```

SwatchPreview is how a color swatch shows transparency: `"Opaque"` ignores it, `"Checker"` draws the color over a checkerboard, and `"Half"` draws the solid color on the left half and the checkerboard on the right.

**Default** `"Checker"`

### SwatchTransparency
Property

```luau
SwatchTransparency: number
```

SwatchTransparency is the transparency of the color swatch.

**Default** `0`

## UIColorPicker

### BarWidth
Property

```luau
BarWidth: number
```

BarWidth is the width in pixels of the hue strip along the right edge of a color picker.

**Default** `20`

### Brightness
Property

```luau
Brightness: number
```

Brightness is the value (the V of HSV) picked in a color picker, from 0 (black) to 1. Dragging up or down changes it.

**Default** `1`

### Hue
Property

```luau
Hue: number
```

Hue is the hue picked in a color picker, from 0 to 1 around the color wheel: red through green and blue back to red. Values outside 0 to 1 wrap.

**Default** `0`

### Saturation
Property

```luau
Saturation: number
```

Saturation is the saturation picked in a color picker, from 0 (gray) to 1 (full color). Dragging left or right changes it.

**Default** `1`

## UIDock

### DockPrefab
Property

```luau
DockPrefab: string
```

DockPrefab is the name of a prefab whose spawned UI root draws in this element's box instead of its own. It needs the `UIDock` component, which `Entity:Add(Component.UIDock)` adds. While the root exists, this element and its children do not draw. Writing `""` returns both to their own places, and destroying either restores the other.

**Default** `""`

## UIFoldable

### HeaderColor
Property

```luau
HeaderColor: vector
```

HeaderColor is the color of the header bar of a collapsible section.

**Default** `Vector3.new(52/255, 56/255, 66/255)`Errors (1)

| Error | When |
| --- | --- |
| `'HeaderColor' is client-only; only client scripts may call it` | Called from a server script. |

### HeaderHeight
Property

```luau
HeaderHeight: number
```

HeaderHeight is the height in pixels of a collapsible section's header bar. A collapsed section shrinks to this height; values below 0 count as 0.

**Default** `28`

### HeaderTransparency
Property

```luau
HeaderTransparency: number
```

HeaderTransparency is the transparency of a collapsible section's header bar.

**Default** `0`

## UIGraphConfig

### GraphZoomMax
Property

```luau
GraphZoomMax: number
```

GraphZoomMax is the highest zoom the mouse wheel reaches.

**Default** `2.0736`

### GraphZoomMin
Property

```luau
GraphZoomMin: number
```

GraphZoomMin is the lowest zoom the mouse wheel reaches.

**Default** `0.232568`

### GraphZoomStep
Property

```luau
GraphZoomStep: number
```

GraphZoomStep is the zoom factor of one mouse wheel notch.

**Default** `1.2`

### LinkFrom
Property

```luau
LinkFrom: Entity?
```

LinkFrom is the graph port where a wire starts.

**Default** `nil`

### LinkTo
Property

```luau
LinkTo: Entity?
```

LinkTo is the graph port where a wire ends.

**Default** `nil`

### PortColor
Property

```luau
PortColor: vector
```

PortColor is the wire color of a graph port.

**Default** `Vector3.new(1, 1, 1)`

### PortTransparency
Property

```luau
PortTransparency: number
```

PortTransparency is the wire transparency of a graph port.

**Default** `0`

## UIGridLayout

### CellPadding
Property

```luau
CellPadding: number
```

CellPadding is the gap in pixels between neighboring cells of a grid, across and down.

**Default** `0`

### CellSize
Property

```luau
CellSize: Vector2 | vector
```

CellSize is the width and height in pixels of each cell of a grid. The grid's children take this size instead of their own.

**Default** `Vector2.new(64, 64)`

### ColumnWidths
Property

```luau
ColumnWidths: {number}
```

ColumnWidths is the width in pixels of up to 16 columns of a grid or table. A non-zero entry replaces the shared cell width for that column; entries left out are 0.

**Default** `{0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0}`

### Columns
Property

```luau
Columns: number
```

Columns is the number of columns of a grid before items wrap to the next line, clamped between 1 and 8192 in layout.

**Default** `1`

### FillColumns
Property

```luau
FillColumns: boolean
```

FillColumns, when true, fits as many `CellSize.X` columns across a grid as its inner width has room for, ignoring `Columns`. `FitColumns` and `ColumnWidths` override it.

**Default** `false`

### FitColumns
Property

```luau
FitColumns: boolean
```

FitColumns, when true, makes each grid column as wide as its widest cell.

**Default** `false`

### FreezeRows
Property

```luau
FreezeRows: number
```

FreezeRows is the number of header lines that stay at the top of a scrolling table while the others scroll under them.

**Default** `1`

### GridLineColor
Property

```luau
GridLineColor: vector
```

GridLineColor is the color of the lines between table cells.

**Default** `Vector3.new(1, 1, 1)`

### GridLineThickness
Property

```luau
GridLineThickness: number
```

GridLineThickness is the width in pixels of the lines between table cells; 0 draws none.

**Default** `1`

### GridLineTransparency
Property

```luau
GridLineTransparency: number
```

GridLineTransparency is the transparency of the lines between table cells, from 0 (opaque) to 1 (invisible).

**Default** `0.75`

### Margins
Property

```luau
Margins: Insets
```

Margins is the space in pixels inside the left, top, right and bottom edges of a list or grid. On a list it reads and writes [MarginLeft](#MarginLeft), [MarginTop](#MarginTop), [MarginRight](#MarginRight) and [MarginBottom](#MarginBottom). On an element with neither layout, writing it adds a grid layout.

**Default** `Insets.Zero`

### ResizableColumns
Property

```luau
ResizableColumns: boolean
```

ResizableColumns, when true, lets players drag the dividers between table columns to resize them.

**Default** `false`

## UIHitSlop

### HitSlopBottom
Property

```luau
HitSlopBottom: number
```

HitSlopBottom is how many points below the element's box the pointer still hits it, without changing drawing or layout; values below 0 count as 0. At script API 58, call `e:Add(Component.UIHitSlop)` before writing it.

**Default** `0`

### HitSlopLeft
Property

```luau
HitSlopLeft: number
```

HitSlopLeft is how many points left of the element's box the pointer still hits it; see [HitSlopBottom](#HitSlopBottom) for behavior.

**Default** `0`

### HitSlopRight
Property

```luau
HitSlopRight: number
```

HitSlopRight is how many points right of the element's box the pointer still hits it; see [HitSlopBottom](#HitSlopBottom) for behavior.

**Default** `0`

### HitSlopTop
Property

```luau
HitSlopTop: number
```

HitSlopTop is how many points above the element's box the pointer still hits it; see [HitSlopBottom](#HitSlopBottom) for behavior.

**Default** `0`

## UIIcon

### IconAlign
Property

```luau
IconAlign: IconAlign
```

IconAlign is the side of the text the icon goes on: `"Left"`, `"Right"`, `"Top"` or `"Bottom"`.

**Default** `"Left"`

### IconGap
Property

```luau
IconGap: number
```

IconGap is the gap in pixels between the icon and the text.

**Default** `6`

### IconSize
Property

```luau
IconSize: number
```

IconSize is the width and height in pixels of the icon.

**Default** `20`

## UIItemList

### SelectedIndex
Property

```luau
SelectedIndex: number
```

SelectedIndex is the 1-based index, in layout order, of the chosen child item, or 0 for none. The selection highlight draws behind that child. In a tab view it is the open tab.

**Default** `0`

### SelectionColor
Property

```luau
SelectionColor: vector
```

SelectionColor is the color of the highlight behind the selected list item.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### SelectionTransparency
Property

```luau
SelectionTransparency: number
```

SelectionTransparency is the transparency of the highlight behind the selected list item, from 0 (opaque) to 1 (invisible).

**Default** `0.65`

## UIJoystick

### StickCenter
Property

```luau
StickCenter: Vector2 | vector
```

StickCenter is the base of the thumbstick, from the element's center, as fractions of its width and height from -0.5 to 0.5. In `"Dynamic"` and `"Following"` modes the base moves to where the touch starts.

**Default** `Vector2.new(0, 0)`

### StickDeadzone
Property

```luau
StickDeadzone: number
```

StickDeadzone is how far the thumb must move, as a fraction of [StickRadius](#StickRadius), before [StickDirection](#StickDirection) leaves (0, 0).

**Default** `0`

### StickDirection
Property

```luau
StickDirection: Vector2 | vector
```

StickDirection is the direction from the thumbstick's base toward the thumb, X and Y from -1 to 1 with +Y down.

**Default** `Vector2.new(0, 0)`

### StickMode
Property

```luau
StickMode: JoystickMode
```

StickMode is how the thumbstick base follows the touch: `"Fixed"` keeps it at [StickCenter](#StickCenter), `"Dynamic"` moves it to where the touch starts, and `"Following"` drags it along when the thumb goes past [StickRadius](#StickRadius).

**Default** `"Fixed"`

### StickRadius
Property

```luau
StickRadius: number
```

StickRadius is how far, in pixels, the thumb can move from the center of the base.

**Default** `50`

### StickTip
Property

```luau
StickTip: Vector2 | vector
```

StickTip is where the thumb is relative to the base, in multiples of [StickRadius](#StickRadius). It returns to (0, 0) on release.

**Default** `Vector2.new(0, 0)`

## UIListLayout

### Align
Property

```luau
Align: UIAlign
```

Align places a list's children across the direction it stacks them: `"Start"`, `"Center"` or `"End"`. It is horizontal when `Axis` is `"Vertical"` and vertical when `Axis` is `"Horizontal"`.

**Default** `"Start"`

### Axis
Property

```luau
Axis: UIDirection
```

Axis is the direction a list stacks its children: `"Vertical"` top to bottom, or `"Horizontal"` left to right.

**Default** `"Vertical"`

### Justify
Property

```luau
Justify: UIAlign
```

Justify places the run of children along the stacking axis of a list: `"Start"`, `"Center"` or `"End"`. A `"Grow"` child fills the spare space, so Justify does nothing.

**Default** `"Start"`

### MarginBottom
Property

```luau
MarginBottom: number
```

MarginBottom is the space in pixels inside the bottom edge of a list.

**Default** `0`

### MarginLeft
Property

```luau
MarginLeft: number
```

MarginLeft is the space in pixels inside the left edge of a list.

**Default** `0`

### MarginRight
Property

```luau
MarginRight: number
```

MarginRight is the space in pixels inside the right edge of a list.

**Default** `0`

### MarginTop
Property

```luau
MarginTop: number
```

MarginTop is the space in pixels inside the top edge of a list.

**Default** `0`

### Spacing
Property

```luau
Spacing: number
```

Spacing is the gap in pixels between a list's children along the direction it stacks them.

**Default** `0`

## UIListStripe

### StripeColor
Property

```luau
StripeColor: vector
```

StripeColor is the color of every other line of a list or grid.

**Default** `Vector3.new(1, 1, 1)`

### StripeTransparency
Property

```luau
StripeTransparency: number
```

StripeTransparency is the transparency of the stripes, from 0 (opaque) to 1 (invisible).

**Default** `0.94`

## UIMenu

### HighlightColor
Property

```luau
HighlightColor: vector
```

HighlightColor is the background color of a menu item or dropdown entry under the pointer.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### HighlightTransparency
Property

```luau
HighlightTransparency: number
```

HighlightTransparency is the transparency of the background of a menu item or dropdown entry under the pointer.

**Default** `0`

### MenuCheck
Property

```luau
MenuCheck: boolean
```

MenuCheck, when true, makes a menu item keep room at its left edge for a check mark or radio dot.

**Default** `false`

### Open
Property

```luau
Open: boolean
```

Open, when true, opens the dropdown's list. A click outside sets it to false.

**Default** `false`

### PanelColor
Property

```luau
PanelColor: vector
```

PanelColor is the background color of a popup menu or dropdown list.

**Default** `Vector3.new(0.12, 0.12, 0.14)`

### PanelTransparency
Property

```luau
PanelTransparency: number
```

PanelTransparency is the transparency of a popup menu or dropdown list's background.

**Default** `0.04`

### Radio
Property

```luau
Radio: boolean
```

Radio, when true, draws a round radio dot in place of a square check mark.

**Default** `false`

### Shortcut
Property

```luau
Shortcut: string
```

Shortcut is text shown at the right of a menu item, such as `"Ctrl+S"`. It does not bind the key.

**Default** `""`

## UIMultiSelect

### MultiSelectColor
Property

```luau
MultiSelectColor: vector
```

MultiSelectColor is the color of the box a player drags to select several elements, and of the highlight behind each selected child.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### MultiSelectTransparency
Property

```luau
MultiSelectTransparency: number
```

MultiSelectTransparency is the transparency of the multi-select drag box and the highlight behind each selected child.

**Default** `0.65`

### MultiSelected
Property

```luau
MultiSelected: boolean
```

MultiSelected, when true, makes the element part of the current multiple selection.

**Default** `false`

## UINumberField

### Number
Property

```luau
Number: number
```

Number is the value of a number field. Player input keeps it between [NumberMin](#NumberMin) and [NumberMax](#NumberMax).

**Default** `0`Errors (1)

| Error | When |
| --- | --- |
| `'Number' is client-only; only client scripts may write it` | Written from a server script. |

### NumberMax
Property

```luau
NumberMax: number
```

NumberMax is the highest value the player can enter.

**Default** `100`

### NumberMin
Property

```luau
NumberMin: number
```

NumberMin is the lowest value the player can enter.

**Default** `0`

### NumberStep
Property

```luau
NumberStep: number
```

NumberStep is how much a number field changes per drag step or arrow key. 0 lets the value change smoothly.

**Default** `1`

## UIOrder

### ClipsDescendants
Property

```luau
ClipsDescendants: boolean
```

ClipsDescendants, when true, cuts off the elements under this one at its edges.

**Default** `false`

### Disabled
Property

```luau
Disabled: boolean
```

Disabled, when true, dims the element and stops it from taking the pointer, so no hover, click or activation events fire.

**Default** `false`

### GroupTransparency
Property

```luau
GroupTransparency: number
```

GroupTransparency fades the element and every element under it, from 0 (as authored) to 1 (invisible), including an open popup, menu, dropdown panel or dialog. On a `SurfaceCanvas` or `BillboardCanvas` it fades the whole canvas. An element that takes the pointer still does at 1; set `Visible` to false to stop it.

**Default** `0`

### LayoutOrder
Property

```luau
LayoutOrder: number
```

LayoutOrder is the order of an element among its siblings in a list or grid: lower numbers come first, and equal numbers keep the order they were added in.

**Default** `0`

### UIRoot
Property

```luau
UIRoot: boolean
```

UIRoot, when true, makes the element the top of its own screen layer. An element under `World.Viewport.Screen` draws only when it or an ancestor below `World.Viewport.Screen` has UIRoot set to true.

**Default** `false`

### ZIndex
Property

```luau
ZIndex: number
```

ZIndex is which of overlapping siblings draws on top: higher numbers draw in front, and equal numbers draw in tree order, later siblings on top.

**Default** `0`

### Selectable
Property

```luau
Selectable: boolean
```

Selectable, when true, lets the arrow keys, d-pad and left stick move the selection onto the element. When it is false, the pointer can still press it.

**Default** `true`

### SelectionGroup
Property

```luau
SelectionGroup: boolean
```

SelectionGroup, when true, keeps the arrow keys, d-pad and left stick from moving the selection out of this container, so a player in an inventory window cannot step onto the hotbar behind it. A script write to [`Input.Selected`](../Input/#Selected) can still select outside it.

**Default** `false`

### SelectionRing
Property

```luau
SelectionRing: boolean
```

SelectionRing, when true, draws the blue ring around the element while it is selected. False leaves the selected look to the element, which can draw it from `SelectionChanged`.

**Default** `true`

## UIPlaceholderColor

### PlaceholderColor
Property

```luau
PlaceholderColor: vector
```

PlaceholderColor is the color of a text box's [PlaceholderText](../UITextInput/#PlaceholderText). Until it is written, the placeholder draws in a dim gray.

**Default** `Vector3.new(0.7, 0.7, 0.7)`

### SearchBox
Property

```luau
SearchBox: boolean
```

SearchBox, when true, shows a clear button at the right end of the text box while it has text. Clicking it sets `Text` to `""`.

**Default** `false`

## UIRadialFill

### FillAmount
Property

```luau
FillAmount: number
```

FillAmount is how much of a round progress fill shows, from 0 (empty) to 1 (the full circle).

**Default** `1`

### FillMode
Property

```luau
FillMode: RadialFillDirection
```

FillMode is the way a round progress fill sweeps: `"Clockwise"`, `"Counterclockwise"`, or `"BothWays"` from the top center.

**Default** `"Clockwise"`

## UIRadioButton

### CircleColor
Property

```luau
CircleColor: vector
```

CircleColor is the color of a radio button's outer ring.

**Default** `Vector3.new(1, 1, 1)`

### CircleTransparency
Property

```luau
CircleTransparency: number
```

CircleTransparency is the transparency of a radio button's outer ring, from 0 (opaque) to 1 (invisible).

**Default** `0.94`

### DotColor
Property

```luau
DotColor: vector
```

DotColor is the color of the dot of a selected radio button.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### DotTransparency
Property

```luau
DotTransparency: number
```

DotTransparency is the transparency of a radio button's dot, from 0 (opaque) to 1 (invisible).

**Default** `0`

### RadioGroup
Property

```luau
RadioGroup: number
```

RadioGroup is the number that ties radio buttons together: selecting one unselects the others with the same number.

**Default** `0`

### Selected
Property

```luau
Selected: boolean
```

Selected, when true, makes this radio button the chosen option of its group.

**Default** `false`

## UIRepeat

### ArrowDirection
Property

```luau
ArrowDirection: string
```

ArrowDirection is the direction the button's arrow points: `"Left"`, `"Right"`, `"Up"` or `"Down"`.

**Default** `"Right"`

### Cursor
Property

```luau
Cursor: CursorShape
```

Cursor is the cursor shape shown while the pointer is over the element. It takes a `CursorShape` name, such as `"Pointer"` or `"Text"`. `"Auto"` uses the nearest ancestor's cursor.

**Default** `"Auto"`

### LinkUrl
Property

```luau
LinkUrl: string
```

LinkUrl is the `http://` or `https://` address the button opens in the player's browser. Setting it underlines the button's text.

**Default** `""`

### RepeatDelay
Property

```luau
RepeatDelay: number
```

RepeatDelay is how many seconds a button or arrow key is held before it repeats every [RepeatInterval](#RepeatInterval).

**Default** `0.275`

### RepeatInterval
Property

```luau
RepeatInterval: number
```

RepeatInterval is the number of seconds between repeats while a button or key stays held.

**Default** `0.05`

### ShadeFill
Property

```luau
ShadeFill: boolean
```

ShadeFill, when true, lightens the fill of a clickable element under the pointer, and more while pressed.

**Default** `false`

## UIScreenInsets

### InsetEdge
Property

```luau
InsetEdge: string
```

InsetEdge is the screen edge this element keeps clear for elements that set [ScreenInsets](#ScreenInsets): `"Top"`, `"Right"`, `"Bottom"` or `"Left"`. Only a visible element on the screen canvas reserves space.

**Default** `"Top"`

### ScreenInsets
Property

```luau
ScreenInsets: string
```

ScreenInsets is which core UI screen edges the element stays clear of: `"None"`, `"CoreUISafeInsets"`, or `"TopbarSafeInsets"`. `"CoreUISafeInsets"` lays the element out in the screen minus every edge reserved with [InsetEdge](#InsetEdge), and `"TopbarSafeInsets"` minus only the top edge. It works only in the screen UI.

**Default** `"None"`

## UIScrollBar

### ScrollBarMax
Property

```luau
ScrollBarMax: number
```

ScrollBarMax is the end of a scroll bar's range, in units the script picks.

**Default** `100`

### ScrollBarMin
Property

```luau
ScrollBarMin: number
```

ScrollBarMin is the start of a scroll bar's range, in units the script picks.

**Default** `0`

### ScrollBarPage
Property

```luau
ScrollBarPage: number
```

ScrollBarPage is how much of a scroll bar's range shows at once, in the units of [ScrollBarMin](#ScrollBarMin) and [ScrollBarMax](#ScrollBarMax).

**Default** `10`

### ScrollBarValue
Property

```luau
ScrollBarValue: number
```

ScrollBarValue is the scroll position. Dragging or clicking the bar changes it and keeps it between [ScrollBarMin](#ScrollBarMin) and `ScrollBarMax - ScrollBarPage`.

**Default** `0`

## UISeparator

### LabelText
Property

```luau
LabelText: string
```

LabelText is text drawn centered in a separator line, splitting it in two. An empty string draws a plain line.

**Default** `""`

### LineColor
Property

```luau
LineColor: vector
```

LineColor is the color of a separator's line.

**Default** `Vector3.new(0.43, 0.43, 0.5)`

### LineThickness
Property

```luau
LineThickness: number
```

LineThickness is the thickness in pixels of a separator's line.

**Default** `1`

### LineTransparency
Property

```luau
LineTransparency: number
```

LineTransparency is the transparency of a separator's line.

**Default** `0.5`

## UISlider

### FillColor
Property

```luau
FillColor: vector
```

FillColor is the color of the slider track between its start and the thumb.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### FillImage
Property

```luau
FillImage: string | DynamicImage
```

FillImage is the asset id of the image on the filled part of the slider track. `"0"` draws plain `FillColor`.

**Default** `"0"`

### FillTransparency
Property

```luau
FillTransparency: number
```

FillTransparency is the transparency of the filled part of the slider track, from 0 (opaque) to 1 (invisible).

**Default** `0`

### HighValue
Property

```luau
HighValue: number
```

HighValue is the step of the upper thumb of a two-thumb range slider, from 0 to `Steps - 1`. Dragging never puts it below the lower thumb.

**Default** `0`

### MaxValue
Property

```luau
MaxValue: number
```

MaxValue is the highest value of a slider.

**Default** `1`

### MinValue
Property

```luau
MinValue: number
```

MinValue is the lowest value of a slider.

**Default** `0`

### SliderFormat
Property

```luau
SliderFormat: string
```

SliderFormat is a format string for the slider's value label, with string formatting specifiers for the number. An empty string shows the plain number.

**Default** `""`

### SliderValue
Property

```luau
SliderValue: number
```

SliderValue is the current value of a slider. Dragging moves it between [MinValue](#MinValue) and [MaxValue](#MaxValue) and fires `Activated`.

**Default** `0`

### Steps
Property

```luau
Steps: number
```

Steps is the number of stops along a slider's track, from 2 to 255.

**Default** `2`

### ThumbColor
Property

```luau
ThumbColor: vector
```

ThumbColor is the color of the slider's thumb.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### ThumbCornerRadius
Property

```luau
ThumbCornerRadius: number
```

ThumbCornerRadius is the corner radius in pixels, 0 to 1000, of the slider's thumb. 0 draws a round thumb.

**Default** `0`

### ThumbImage
Property

```luau
ThumbImage: string | DynamicImage
```

ThumbImage is the asset id of the image on the slider's thumb. `"0"` draws a plain thumb in `ThumbColor`.

**Default** `"0"`

### ThumbSize
Property

```luau
ThumbSize: number
```

ThumbSize is the diameter of a round slider thumb or the side of a square one, in pixels from 0 to 1000.

**Default** `14`

### ThumbTransparency
Property

```luau
ThumbTransparency: number
```

ThumbTransparency is the transparency of the slider's thumb, from 0 (opaque) to 1 (invisible).

**Default** `0`

### TickColor
Property

```luau
TickColor: vector
```

TickColor is the color of the tick marks along the slider's track.

**Default** `Vector3.new(1, 1, 1)`

### TickLength
Property

```luau
TickLength: number
```

TickLength is the length in pixels, 0 to 1000, of the tick marks across the slider's track; 0 draws none.

**Default** `8`

### TickTransparency
Property

```luau
TickTransparency: number
```

TickTransparency is the transparency of the tick marks, from 0 (opaque) to 1 (invisible).

**Default** `0.75`

### TrackAxis
Property

```luau
TrackAxis: UIDirection
```

TrackAxis is the way the slider runs: `"Horizontal"` left to right, or `"Vertical"` up and down.

**Default** `"Horizontal"`

### TrackColor
Property

```luau
TrackColor: vector
```

TrackColor is the color of the unfilled part of the slider's track.

**Default** `Vector3.new(1, 1, 1)`

### TrackImage
Property

```luau
TrackImage: string | DynamicImage
```

TrackImage is the asset id of the image on the unfilled part of the slider's track. `"0"` draws a plain track in `TrackColor`.

**Default** `"0"`

### TrackThickness
Property

```luau
TrackThickness: number
```

TrackThickness is the thickness in pixels, 0 to 1000, of the slider's track.

**Default** `6`

### TrackTransparency
Property

```luau
TrackTransparency: number
```

TrackTransparency is the transparency of the unfilled track, from 0 (opaque) to 1 (invisible).

**Default** `0.94`

### Value
Property

```luau
Value: number
```

Value is the step the slider's thumb is on, from 0 to `Steps - 1`. Dragging the thumb changes it and fires `Activated`.

**Default** `0`

## UISurface

### SurfaceCanvasSizeX
Property

```luau
SurfaceCanvasSizeX: number
```

SurfaceCanvasSizeX is the width in pixels of the 2D canvas drawn on a face of the parent part.

**Default** `800`Errors (1)

| Error | When |
| --- | --- |
| `'SurfaceCanvasSizeX' is runtime state; only a server script writes it` | Written from a client script. |

### SurfaceCanvasSizeY
Property

```luau
SurfaceCanvasSizeY: number
```

SurfaceCanvasSizeY is the height in pixels of the 2D canvas drawn on a face of the parent part.

**Default** `600`

### SurfaceFace
Property

```luau
SurfaceFace: Face
```

SurfaceFace is the face of the parent part the surface UI draws on: `"Right"`, `"Top"`, `"Back"`, `"Left"`, `"Bottom"` or `"Front"`.

**Default** `"Front"`

### SurfaceLightInfluence
Property

```luau
SurfaceLightInfluence: number
```

SurfaceLightInfluence is how much scene lighting shades the surface canvas, from 0 (always full brightness) to 255 (lit like the scene).

**Default** `255`

### SurfaceMaxDistance
Property

```luau
SurfaceMaxDistance: number
```

SurfaceMaxDistance is how far, in world units, the local character can be from the surface and still use its controls; 0 allows any distance.

**Default** `0`

### SurfacePixelsPerUnit
Property

```luau
SurfacePixelsPerUnit: number
```

SurfacePixelsPerUnit is how many canvas pixels cover one world unit of the face. When positive it sets the canvas size; 0 uses [SurfaceCanvasSizeX](#SurfaceCanvasSizeX) and [SurfaceCanvasSizeY](#SurfaceCanvasSizeY).

**Default** `50`

### UISurfaceAlwaysOnTop
Property

```luau
UISurfaceAlwaysOnTop: boolean
```

UISurfaceAlwaysOnTop, when true, draws the surface UI in front of everything in the 3D scene.

**Default** `false`

## UITableHeader

### HeaderCell
Property

```luau
HeaderCell: boolean
```

HeaderCell, when true, makes the grid cell look and work as a clickable column header.

**Default** `false`

### SortColumn
Property

```luau
SortColumn: number
```

SortColumn is the column, counted from 0, that a table sorts by, or -1 for none. Clicking a sortable column header changes `SortColumn`; a column that does not exist turns sorting off.

**Default** `-1`

### SortDescending
Property

```luau
SortDescending: boolean
```

SortDescending, when true, sorts the table from highest to lowest.

**Default** `false`

## UITabs

### SelectedTabColor
Property

```luau
SelectedTabColor: vector
```

SelectedTabColor is the color of the open tab's button.

**Default** `Vector3.new(59/255, 130/255, 245/255)`

### SelectedTabTransparency
Property

```luau
SelectedTabTransparency: number
```

SelectedTabTransparency is the transparency of the open tab's button.

**Default** `0`

### TabColor
Property

```luau
TabColor: vector
```

TabColor is the color of the buttons of tabs that are not open.

**Default** `Vector3.new(31/255, 31/255, 36/255)`

### TabTransparency
Property

```luau
TabTransparency: number
```

TabTransparency is the transparency of the buttons of tabs that are not open.

**Default** `0`

## UITextStyle

### Bold
Property

```luau
Bold: boolean
```

Bold reads true when [FontWeight](#FontWeight) is 600 or more. Writing true sets `FontWeight` to 700 and false sets it to 400.

**Default** `false`

### FontFamily
Property

```luau
FontFamily: LabelFont
```

FontFamily is the typeface of the text: `"Arimo"`, `"Montserrat"`, `"Fredoka"`, `"Nunito"`, `"Roboto"`, `"RobotoMono"`, `"Oswald"`, `"Merriweather"`, `"Bangers"`, `"LuckiestGuy"`, `"PressStart2P"`, `"PermanentMarker"` or `"Creepster"`. Spaces and case do not count, so `"Press Start 2P"` works. A character the family lacks draws in Arimo, then in the emoji font.

**Default** `"Arimo"`

### FontWeight
Property

```luau
FontWeight: number
```

FontWeight is the weight of the text, from 100 (thin) through 400 (regular) and 700 (bold) to 900 (black). Values clamp between 1 and 1000.

**Default** `400`

### Italic
Property

```luau
Italic: boolean
```

Italic, when true, slants the text by 14 degrees.

**Default** `false`

### LineHeight
Property

```luau
LineHeight: number
```

LineHeight is the spacing of text lines as a multiple of the font's line spacing, from 1 to 3.

**Default** `1`

### NoTranslate
Property

```luau
NoTranslate: boolean
```

NoTranslate, when true, shows the element's `Text` as written, never translated to the player's language.

**Default** `false`

### RichText
Property

```luau
RichText: boolean
```

RichText, when true, draws `Text` as markup with lowercase `<b>` (weight 700), `<i>`, `<font color weight>`, `<br />` and the `&lt;` `&gt;` `&quot;` `&apos;` `&amp;` escapes. Markup that does not parse draws as written, and a text box ignores `RichText`.

**Default** `false`

> **Example**

```luau
-- Client script.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local label = World.Spawn({
    Box = {},
    UIRichText = true,
    UITextSource = {
        Text = 'Score: 10 <font color="#ff4040">-2</font>',
    },
})
label.Parent = screen
```

### Text
Property

```luau
Text: string
```

Text is the text of a label, text box or button. With a `"Fit"` size mode, the element sizes to it.

**Default** `""`

### TextColor
Property

```luau
TextColor: vector
```

TextColor is the color of the text.

**Default** `Vector3.new(1, 1, 1)`

### TextSize
Property

```luau
TextSize: number
```

TextSize is the height of the text in pixels, from 1 to 512.

**Default** `14`

### TextStrokeColor
Property

```luau
TextStrokeColor: vector
```

TextStrokeColor is the color of the outline around the text.

**Default** `Vector3.new(0, 0, 0)`

### TextStrokeScale
Property

```luau
TextStrokeScale: number
```

TextStrokeScale, from 0 to 0.1, adds `TextStrokeScale * TextSize` pixels to [TextStrokeWidth](#TextStrokeWidth), so the outline keeps its ratio to the text at any size. Larger values make outlines overlap neighboring letters.

**Default** `0`

### TextStrokeTransparency
Property

```luau
TextStrokeTransparency: number
```

TextStrokeTransparency is the transparency of the text outline, from 0 (opaque) to 1 (invisible).

**Default** `1`

### TextStrokeWidth
Property

```luau
TextStrokeWidth: number
```

TextStrokeWidth is how many pixels, from 0 to 64, the text outline grows outward, clamped to about `TextSize / 6`. With [TextStrokeScale](#TextStrokeScale) also 0, there is no outline.

**Default** `0`

### TextTransparency
Property

```luau
TextTransparency: number
```

TextTransparency is the transparency of the text, from 0 (opaque) to 1 (invisible).

**Default** `0`

### TextTruncate
Property

```luau
TextTruncate: string
```

TextTruncate is how a line of text that runs past the element's width ends. `"AtEnd"` ends the line at the last letter that fits and draws an ellipsis; `"None"` lets it run past. A text box and wrapped text are not affected.

**Default** `"None"`

### TextWrapped
Property

```luau
TextWrapped: boolean
```

TextWrapped, when true, breaks lines at spaces to fit the element's width. When false, a long line is cut off or runs past the element.

**Default** `false`

### TextXAlignment
Property

```luau
TextXAlignment: TextAlignX
```

TextXAlignment aligns the text horizontally in the element: `"Left"`, `"Center"` or `"Right"`.

**Default** `"Left"`

### TextYAlignment
Property

```luau
TextYAlignment: TextAlignY
```

TextYAlignment aligns the text vertically in the element: `"Top"`, `"Center"` or `"Bottom"`.

**Default** `"Top"`

## UIToggle

### KnobColor
Property

```luau
KnobColor: vector
```

KnobColor is the color of a toggle switch's knob.

**Default** `Vector3.new(1, 1, 1)`

### KnobImage
Property

```luau
KnobImage: string | DynamicImage
```

KnobImage is the asset id of the image on a toggle switch's knob. `"0"` draws a plain knob in `KnobColor`.

**Default** `"0"`

### KnobInset
Property

```luau
KnobInset: number
```

KnobInset is the gap in pixels between a toggle switch's track and knob.

**Default** `2`

### KnobTransparency
Property

```luau
KnobTransparency: number
```

KnobTransparency is the transparency of a toggle switch's knob, from 0 (opaque) to 1 (invisible).

**Default** `0`

### Mixed
Property

```luau
Mixed: boolean
```

Mixed, when true, places a toggle switch's knob in the middle. Clicking clears Mixed and flips `On`.

**Default** `false`

### OffColor
Property

```luau
OffColor: vector
```

OffColor is the color of a toggle switch's track while `On` is false.

**Default** `Vector3.new(1, 1, 1)`

### OffImage
Property

```luau
OffImage: string | DynamicImage
```

OffImage is the asset id of the image on a toggle switch's track while it is off. `"0"` draws a plain track in `OffColor`.

**Default** `"0"`

### OffTransparency
Property

```luau
OffTransparency: number
```

OffTransparency is the transparency of a toggle switch's track while it is off, from 0 (opaque) to 1 (invisible).

**Default** `0.94`

### OnColor
Property

```luau
OnColor: vector
```

OnColor is the color of a toggle switch's track while `On` is true.

**Default** `Vector3.new(0.23, 0.51, 0.96)`

### OnImage
Property

```luau
OnImage: string | DynamicImage
```

OnImage is the asset id of the image on a toggle switch's track while it is on. `"0"` draws a plain track in `OnColor`.

**Default** `"0"`

### OnTransparency
Property

```luau
OnTransparency: number
```

OnTransparency is the transparency of a toggle switch's track while it is on, from 0 (opaque) to 1 (invisible).

**Default** `0`

### SwitchWidth
Property

```luau
SwitchWidth: number
```

SwitchWidth is the width in pixels of a toggle switch's track; 0 makes it twice the element's height.

**Default** `0`

### TogglePrefab
Property

```luau
TogglePrefab: string
```

TogglePrefab is the name of a prefab whose spawned UI root this button shows or hides when clicked. The engine sets the button's `On` while that root is visible.

**Default** `""`

### ToggleTarget
PropertyClient onlyRead only

```luau
ToggleTarget: Entity?
```

ToggleTarget is the `UIRoot` that [TogglePrefab](#TogglePrefab) names, or nil while none exists.

**Default** `nil`

### UIToggleButton
Property

```luau
UIToggleButton: boolean
```

UIToggleButton, when true, makes the button stay pressed after a click and pop back up on the next click.

**Default** `false`

## UITreeView

### BranchColor
Property

```luau
BranchColor: vector
```

BranchColor is the color of the lines that join parent and child nodes in a tree view.

**Default** `Vector3.new(150/255, 155/255, 168/255)`

### BranchTransparency
Property

```luau
BranchTransparency: number
```

BranchTransparency is the transparency of the tree view lines.

**Default** `0`

### Folded
Property

```luau
Folded: boolean
```

Folded, when true, collapses the tree node and hides everything under it.

**Default** `false`

### Indent
Property

```luau
Indent: number
```

Indent is how far, in pixels, each level of a tree view moves its children to the right.

**Default** `16`

## UIVectorField

### VectorCount
Property

```luau
VectorCount: number
```

VectorCount is how many fields a vector input shows: 2 (X, Y) or 3 (X, Y, Z).

**Default** `3`

### VectorMax
Property

```luau
VectorMax: number
```

VectorMax is the highest value a vector input's fields take, ignored at or below [VectorMin](#VectorMin).

**Default** `0`

### VectorMin
Property

```luau
VectorMin: number
```

VectorMin is the lowest value a vector input's fields take, ignored at or above [VectorMax](#VectorMax).

**Default** `0`

### VectorSpeed
Property

```luau
VectorSpeed: number
```

VectorSpeed is how much a vector input field changes per pixel the pointer drags sideways.

**Default** `0.1`Errors (1)

| Error | When |
| --- | --- |
| `'VectorSpeed' is client-only; only client scripts may write it` | Written from a server script. |

### VectorValue
Property

```luau
VectorValue: vector
```

VectorValue is the vector a vector input shows and edits. Dragging or typing in a field changes it and fires `Activated`.

**Default** `Vector3.new(0, 0, 0)`

## UIWindow

### GripSize
Property

```luau
GripSize: number
```

GripSize is the size in pixels of the square resize handle in a window's corner.

**Default** `16`

### TitleHeight
Property

```luau
TitleHeight: number
```

TitleHeight is the height in pixels of a window's title bar, which the player drags to move the window.

**Default** `32`

### Floating
Property

```luau
Floating: boolean
```

Floating, when true, takes the element out of its parent's list or grid layout. Its `Position` and `AnchorPoint` place it in the parent's box.

**Default** `false`

## UvTransform

### Angle
Property

```luau
Angle: number
```

Angle turns the texture, in degrees, around the UV center (0.5, 0.5).

**Default** `0`

### Offset
Property

```luau
Offset: vector
```

Offset slides the texture by X and Y texture widths along U and V; Z is ignored.

**Default** `Vector3.new(0, 0, 0)`

> **Example**

```luau
-- Server script in a conveyor part with a textured material.
self:Add(Component.UvTransform)
local SPEED = 0.5 -- widths per second

function Update(dt: number)
    local uv = self.UvTransform
    if uv then
        local x = (uv.Offset.X + SPEED * dt) % 1
        uv.Offset = Vector2.new(x, 0)
    end
end
```

### Tiling
Property

```luau
Tiling: vector
```

Tiling scales the U and V texture coordinates by X and Y; Z is ignored. Values above 1 repeat the texture, values between 0 and 1 stretch it, and negative values mirror it. Triplanar and stud materials, and the clothing layer that [Color](#Color) describes, ignore `UvTransform`.

**Default** `Vector3.new(1, 1, 0)`

## Velocity

### Velocity
Property

```luau
Velocity: vector
```

Velocity is the linear velocity of the body in units per second, in world space. On a member of a welded assembly, Velocity is the velocity of that member's point.

Write a character's Velocity from a server script; a client write does not move it. A write on a body part such as the `Left Leg` that `Component.Collider.Touched` passes does nothing, so write Velocity on its `Character`.

**Default** `Vector3.new(0, 0, 0)`

> **Effects**

- On a static body, Velocity moves the surface while the part stays put, as on a conveyor belt. Parts and characters on it ride along.
- On a static part with a water material, Velocity is the current that floating parts and swimming characters drift with.

> **Example**

```luau
-- Server script in a jump pad part.
local launch = Vector3.new(0, 60, 0)

self:On(Component.Collider.Touched, function(hit: Entity)
    if hit.Character then
        hit.Velocity = launch
    end
end)
```

## WeldBreak

### BreakForce
Property

```luau
BreakForce: number
```

BreakForce is the reaction force in Newtons that breaks the part's weld or assembly link. When a physics step pulls harder, the part and the members below it fly off as one body. 0 never breaks, and a weld to a character never breaks.

**Default** `0`

### BreakTorque
Property

```luau
BreakTorque: number
```

BreakTorque is the reaction torque in Newton-meters that breaks the part's weld or assembly link, as [BreakForce](#BreakForce) does for force.

**Default** `0`

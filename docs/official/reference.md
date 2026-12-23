<!-- Source: https://docs.luduvo.com/reference/ -->

# Reference

Every system, class, type and function a Luau script can use.

## Systems

Engine systems every script can use by name, such as `World` and `Physics`.

| Name | Summary |
| --- | --- |
| [Animation](Animation/) | Animation has the numbers scripts need to write a character's Animator.Layers: the first layer scripts may write and the limb mask flags. |
| [Audio](Audio/) | Audio plays one-shot 2D and 3D sounds, controls mixer bus volumes, and sets how loud touching parts sound. |
| [Chat](Chat/) | Chat sends player chat messages, posts system announcements, shows chat bubbles, runs server slash commands and delivery filters, and fires signals when chat events arrive. |
| [CloudStore](CloudStore/) | CloudStore saves player data in the cloud, where every server of the place can read it. |
| [Content](Content/) | Content downloads published assets by id, spawns downloaded scenes, and looks up player avatars and headshots. |
| [Csg](Csg/) | Csg combines parts into one solid shape, called a union, and takes unions apart again. |
| [Emoji](Emoji/) | Emoji looks up the built-in emojis by shortcode, picker category, and search words. |
| [Input](Input/) | Input reads the local player's keyboard, mouse, gamepad, touch, and VR controller input and sets the cursor and UI selection. |
| [Locale](Locale/) | Locale gets and sets the place's language, loads in-memory place translations, and formats translated strings. |
| [Marketplace](Marketplace/) | Marketplace sells the products of your place for Lunes, the platform currency. |
| [Materials](Materials/) | Materials lists, reads, defines, and removes the surface materials of a place. |
| [Net](Net/) | Net declares typed client-server messages and sends them between players and the server. |
| [Particles](Particles/) | Particles provides one-shot particle spawning, the built-in Sparks preset, and platform texture ids. |
| [Physics](Physics/) | Physics has the place-wide simulation settings, the collision groups, and the spatial queries against collider shapes. |
| [Players](Players/) | Players looks up connected players and their characters, checks admin status, and disconnects players. |
| [Prefabs](Prefabs/) | Prefabs spawns copies of prefabs, inspects which prefab an entity came from, and resets edited copies back to their prefab defaults. |
| [Profiler](Profiler/) | Profiler reads frame times, script times, system times, and custom scope times on the machine that runs the script. |
| [Settings](Settings/) | Settings reads the player's keybinds and device settings from the client settings menu, and reports when the core menu opens or closes. |
| [Store](Store/) | Store saves values by key so they survive a server restart. |
| [Trails](Trails/) | Trails draws short-lived beam and bullet trail segments between two world positions. |
| [Tween](Tween/) | Tween animates entity or world properties from their current values to target values over time. |
| [VR](VR/) | VR reads headset and motion controller poses, velocities, analog inputs, and session state on the local client, and queues controller haptics and play-space recentering. |
| [World](World/) | World is the top of the place's tree of parts and entities. |

## Classes

Entity classes and what every entity has.

| Name | Summary |
| --- | --- |
| [Ambient](Ambient/) | Ambient controls the world's ambient illumination that fills shadows and surfaces no direct light reaches. |
| [Animator](Animator/) | Animator plays and blends skeletal animation clips on a character entity. |
| [Attachment](Attachment/) | Attachment marks either a socket on a character or the root of an accessory that snaps into a matching socket. |
| [BillboardGui](BillboardGui/) | BillboardGui anchors a 2D UI canvas to a 3D world entity so it always faces the camera. |
| [Body](Body/) | Body configures how an entity simulates under physics: motion mode, damping, gravity scaling, axis locks, mass, sleep state, and force or impulse methods. |
| [Box](Box/) | Box gives a 2D interface entity its layout position, size, anchor, sizing mode, and resolved screen rectangle. |
| [BubbleChatSettings](BubbleChatSettings/) | BubbleChatSettings is the replicated world singleton at World.BubbleChatSettings that configures world-space chat bubbles displayed over speaking characters and via Chat.ShowBubble. |
| [Button](Button/) | Button enables pointer, touch, scroll-wheel, drag, and click interaction signals on a 2D interface entity that also has Box. |
| [CameraLens](CameraLens/) | CameraLens configures a camera entity's perspective field of view, clip planes, render layer cull mask, and optional oblique clip plane. |
| [CameraOrbit](CameraOrbit/) | CameraOrbit drives a third-person orbit camera around Subject with mouse, touch, and stick steering, zoom bounds, wall collision avoidance, and subject proximity fade. |
| [Character](Character/) | Character marks a character root entity and controls its movement state machine (CharacterState: "Running", "FreeFall", "Jumping", "Climbing", "Swimming", "Seated", "Ragdoll", "FallingDown", "GettingUp", "Dead", "PlatformStanding", or "Physics"). |
| [CharacterAppearance](CharacterAppearance/) | CharacterAppearance overrides a character's body meshes, face and clothing textures, and limb colors. |
| [ChatSettings](ChatSettings/) | ChatSettings is the replicated world singleton at World.ChatSettings controlling whether the built-in chat bar and chat log accept player messages. |
| [Clouds](Clouds/) | Clouds controls the world's volumetric cloud layer, drawn over the sky and lit by the sun. |
| [Collider](Collider/) | Collider defines the collision shape, trigger behavior, physical surface overrides, assembly membership, and contact signals of an entity. |
| [CsgCombiner](CsgCombiner/) | CsgCombiner combines child parts into one union or intersection that Csg creates. |
| [Entity](Entity/) | Entity is a node in the scene tree: a part, a light, a sound, a character, or a user interface element. |
| [Exposure](Exposure/) | Exposure sets the lower and upper exposure value bounds for automatic exposure. |
| [Flare](Flare/) | Flare controls the world's sun lens flare and sun rays. |
| [Fog](Fog/) | Fog controls atmospheric distance fog that blends distant objects toward a color. |
| [Hearing](Hearing/) | Hearing lets a server entity receive acoustic stimuli emitted with Physics.EmitSound whenever the source lies within radius * Sensitivity. |
| [HingeJoint](HingeJoint/) | HingeJoint links two physics bodies around one pivot axis, with optional angle limits, a rotational motor, and break thresholds. |
| [InputAction](InputAction/) | InputAction defines a named action under an InputContext entity, bound to keys, gamepad buttons, sticks, touch controls, or UI buttons via InputBinding. |
| [Navigation](Navigation/) | Navigation finds walkable paths across the place over a navigation mesh owned by the server. |
| [ParticleEffect](ParticleEffect/) | ParticleEffect groups child ParticleEmitter entities under one random seed, playback clock, and cull distance. |
| [ParticleEmitter](ParticleEmitter/) | ParticleEmitter simulates and renders a pool of particles on its own entity (without Position), parented either to a part or under a ParticleEffect. |
| [PathFollower](PathFollower/) | PathFollower steers a character entity along a walkable path computed from World.Navigation. |
| [PlayerListBoard](PlayerListBoard/) | PlayerListBoard is the client singleton at World.PlayerListBoard describing the active leaderboard columns and sort order generated from components declared with the PlayerList option. |
| [PlayerListTeams](PlayerListTeams/) | PlayerListTeams is the client singleton at World.PlayerListTeams listing the teams shown in the player list in parallel arrays. |
| [PlayerSpawner](PlayerSpawner/) | PlayerSpawner controls how the server spawns and respawns characters for connected players. |
| [RopeJoint](RopeJoint/) | RopeJoint ties two physics bodies together with a maximum distance constraint, with an optional winch motor and break force threshold. |
| [Sound](Sound/) | Sound plays an audio clip on an entity, either in 2D or positioned in 3D space when the entity has Position. |
| [Styles](Styles/) | Styles stores StyleBox overrides keyed by UI part (StylePart) and interaction state (StyleState) on a styled UI entity or World.Theme entity. |
| [Sun](Sun/) | Sun controls the direction, tint, and intensity of the world's directional sunlight. |
| [SunDisk](SunDisk/) | SunDisk draws the sun as a visible disk in an Atmosphere sky when attached to a directional light entity. |
| [SurfaceView](SurfaceView/) | SurfaceView shows what a camera sees, a portal or a mirror on one face of a part. |
| [SwingTwistJoint](SwingTwistJoint/) | SwingTwistJoint joins two physics bodies at a ball pivot with a cone swing limit, axial twist limits, joint friction, and break thresholds. |
| [Timer](Timer/) | Timer counts down on the simulation clock and fires Component.Timer.Finished each time it reaches zero. |
| [UIDialog](UIDialog/) | UIDialog presents a modal confirmation dialog with customizable title and action labels and emits Confirmed or Canceled on the client. |
| [UIGraph](UIGraph/) | UIGraph draws a pannable, zoomable 2D node-graph canvas with curved wire links between UIGraphPort children. |
| [UIListClipper](UIListClipper/) | UIListClipper virtualizes a long scrolling list by recycling a small pool of child item entities and emitting ItemShown whenever a recycled item enters view. |
| [UIPlot](UIPlot/) | UIPlot draws a rolling line or bar graph inside a 2D interface element. |
| [UITextInput](UITextInput/) | UITextInput makes a 2D interface element an editable text box with caret and selection controls, programmatic keyboard focus on the client, and focus signals. |
| [UIViewport](UIViewport/) | UIViewport draws the world as a camera sees it inside a UI element's box. |
| [User](User/) | User is the account identity of a player entity: its user id, its display name, and its round trip time to the server. |
| [Viewport](Viewport/) | Viewport is the client-only singleton at World.Viewport. |
| [Vision](Vision/) | Vision detects entities with VisionTarget inside a local forward cone centered on the viewer's -Z axis, with line-of-sight ray checks on the server. |
| [VisionTarget](VisionTarget/) | VisionTarget marks an entity on the server so entities with Vision can detect it inside their forward sight cone. |
| [Weld](Weld/) | Weld rigidly joins two physics bodies into one moving assembly at their current relative pose. |
| [WheelJoint](WheelJoint/) | WheelJoint attaches a spinning wheel body to a chassis body with spring-damper suspension travel, a drive motor, optional steering, and break thresholds. |
| [Worn](Worn/) | Worn marks an accessory root currently worn by a character. |

## Entity members

The properties and methods of each component an entity can have.

| Name | Summary |
| --- | --- |
| [AeroSurface](Entity/#aero-surface) | Area, CenterOfPressure, InducedDragFactor, LiftSlope, and 2 more |
| [Atmosphere](Entity/#atmosphere) | BackgroundColor, BackgroundEnergyMultiplier, Panorama, PanoramaEnergyMultiplier, and 9 more |
| [Billboard](Entity/#billboard) | BillboardColor, BillboardMaxDistance, BillboardOffset, BillboardOnTop, and 4 more |
| [Border](Entity/#border) | BorderColor, BorderFocusOnly, BorderSizePixel, BorderTransparency |
| [CharacterAnimation](Entity/#character-animation) | AutoLocomotion, CharacterAnimation, RootMotion |
| [CharacterRig](Entity/#character-rig) | CharacterRig |
| [Climbable](Entity/#climbable) | Climbable |
| [CollisionGroup](Entity/#collision-group) | CollisionGroup |
| [Color](Entity/#color) | Color, Transparency |
| [ConsolePrompt](Entity/#console-prompt) | ConsolePrompt, ConsoleRowLine, ConsoleRowPrefix |
| [Decal](Entity/#decal) | Layer, Side, Texture |
| [DirectionalLight](Entity/#directional-light) | DirectionalColor, DirectionalEnergy, DirectionalShadowFill, DirectionalShadowMode, and 1 more |
| [DisplayName](Entity/#display-name) | DisplayName |
| [Image](Entity/#image) | DisabledImage, HoverImage, Image, ImageColor, and 10 more |
| [InputBinding](Entity/#input-binding) | Direction, Down, Input, KeyCode, and 5 more |
| [InputContext](Entity/#input-context) | Enabled, Priority, SelectionScope, Sink |
| [Lifetime](Entity/#lifetime) | Remaining |
| [Light](Entity/#light) | InnerAngle, Intensity, LightColor, LightShadowOff, and 2 more |
| [LocalSpin](Entity/#local-spin) | LocalSpin |
| [Locomotion](Entity/#locomotion) | AirAccelerate, AirMaxWishSpeed, AutoRotate, CharacterPhysics, and 10 more |
| [Mesh](Entity/#mesh) | Mesh |
| [Panel](Entity/#panel) | BackgroundTransparency, CornerRadii, CornerRadius |
| [PbrMaterial](Entity/#pbr-material) | Albedo, Emissive, MetallicRoughness, Normal, and 2 more |
| [Popup](Entity/#popup) | Options, Popup, PopupOpen |
| [Position](Entity/#position) | LocalPosition, LocalRotation, Position, Size |
| [ProgressBar](Entity/#progress-bar) | Progress, ProgressColor, ProgressTrackColor, ProgressTrackTransparency, and 5 more |
| [Rotation](Entity/#rotation) | PivotPoint, Rotation, Scale |
| [ScrollFrame](Entity/#scroll-frame) | CanvasPosition, CanvasSize, ScrollBarThickness, ScrollFollowing |
| [Shape](Entity/#shape) | Type, RenderDisabled, ShadowOff |
| [SoundAttenuation](Entity/#sound-attenuation) | Bus, ConeInnerAngle, ConeOuterAngle, ConeOuterGain, and 4 more |
| [Suspension](Entity/#suspension) | CorneringStiffness, LongitudinalStiffness, PeakFriction, RollingResistance, and 9 more |
| [TimerAutostart](Entity/#timer-autostart) | TimerAutostart, TimerOneShot, TimerPaused |
| [UICheckbox](Entity/#uicheckbox) | BoxColor, BoxTransparency, CheckColor, CheckTransparency, and 1 more |
| [UIColorButton](Entity/#uicolor-button) | SwatchColor, SwatchPreview, SwatchTransparency |
| [UIColorPicker](Entity/#uicolor-picker) | BarWidth, Brightness, Hue, Saturation |
| [UIDock](Entity/#uidock) | DockPrefab |
| [UIFoldable](Entity/#uifoldable) | HeaderColor, HeaderHeight, HeaderTransparency |
| [UIGraphConfig](Entity/#uigraph-config) | GraphZoomMax, GraphZoomMin, GraphZoomStep, LinkFrom, and 3 more |
| [UIGridLayout](Entity/#uigrid-layout) | CellPadding, CellSize, ColumnWidths, Columns, and 8 more |
| [UIHitSlop](Entity/#uihit-slop) | HitSlopBottom, HitSlopLeft, HitSlopRight, HitSlopTop |
| [UIIcon](Entity/#uiicon) | IconAlign, IconGap, IconSize |
| [UIItemList](Entity/#uiitem-list) | SelectedIndex, SelectionColor, SelectionTransparency |
| [UIJoystick](Entity/#uijoystick) | StickCenter, StickDeadzone, StickDirection, StickMode, and 2 more |
| [UIListLayout](Entity/#uilist-layout) | Align, Axis, Justify, MarginBottom, and 4 more |
| [UIListStripe](Entity/#uilist-stripe) | StripeColor, StripeTransparency |
| [UIMenu](Entity/#uimenu) | HighlightColor, HighlightTransparency, MenuCheck, Open, and 4 more |
| [UIMultiSelect](Entity/#uimulti-select) | MultiSelectColor, MultiSelectTransparency, MultiSelected |
| [UINumberField](Entity/#uinumber-field) | Number, NumberMax, NumberMin, NumberStep |
| [UIOrder](Entity/#uiorder) | ClipsDescendants, Disabled, GroupTransparency, LayoutOrder, and 5 more |
| [UIPlaceholderColor](Entity/#uiplaceholder-color) | PlaceholderColor, SearchBox |
| [UIRadialFill](Entity/#uiradial-fill) | FillAmount, FillMode |
| [UIRadioButton](Entity/#uiradio-button) | CircleColor, CircleTransparency, DotColor, DotTransparency, and 2 more |
| [UIRepeat](Entity/#uirepeat) | ArrowDirection, Cursor, LinkUrl, RepeatDelay, and 2 more |
| [UIScreenInsets](Entity/#uiscreen-insets) | InsetEdge, ScreenInsets |
| [UIScrollBar](Entity/#uiscroll-bar) | ScrollBarMax, ScrollBarMin, ScrollBarPage, ScrollBarValue |
| [UISeparator](Entity/#uiseparator) | LabelText, LineColor, LineThickness, LineTransparency |
| [UISlider](Entity/#uislider) | FillColor, FillImage, FillTransparency, HighValue, and 19 more |
| [UISurface](Entity/#uisurface) | SurfaceCanvasSizeX, SurfaceCanvasSizeY, SurfaceFace, SurfaceLightInfluence, and 3 more |
| [UITableHeader](Entity/#uitable-header) | HeaderCell, SortColumn, SortDescending |
| [UITabs](Entity/#uitabs) | SelectedTabColor, SelectedTabTransparency, TabColor, TabTransparency |
| [UITextStyle](Entity/#uitext-style) | Bold, FontFamily, FontWeight, Italic, and 15 more |
| [UIToggle](Entity/#uitoggle) | KnobColor, KnobImage, KnobInset, KnobTransparency, and 11 more |
| [UITreeView](Entity/#uitree-view) | BranchColor, BranchTransparency, Folded, Indent |
| [UIVectorField](Entity/#uivector-field) | VectorCount, VectorMax, VectorMin, VectorSpeed, and 1 more |
| [UIWindow](Entity/#uiwindow) | GripSize, TitleHeight, Floating |
| [UvTransform](Entity/#uv-transform) | Angle, Offset, Tiling |
| [Velocity](Entity/#velocity) | Velocity |
| [WeldBreak](Entity/#weld-break) | BreakForce, BreakTorque |

## Objects

Ready-made entities that Studio inserts, and the components each one starts with.

| Name | Summary |
| --- | --- |
| [BillboardGui](classes/BillboardGui/) | A 2D UI canvas that floats over its parent part and always faces the camera. |
| [Character](classes/Character/) | A rigged, physically simulated avatar with humanoid locomotion, health, and animations. |
| [Clouds](classes/Clouds/) | The volumetric cloud layer, drawn over every sky and lit by the Sun. |
| [Decal](classes/Decal/) | An image texture projected onto a face of a 3D part. |
| [DirectionalLight](classes/DirectionalLight/) | A sun or moon light source that illuminates the world with parallel rays. |
| [Environment](classes/Environment/) | Global atmosphere, skybox, ambient lighting, and post-processing exposure. |
| [Frame](classes/Frame/) | A rectangular 2D panel that displays a background fill, border stroke, and rounded corners. |
| [ImageLabel](classes/ImageLabel/) | A 2D element that displays a static or animated image texture. |
| [InputAction](classes/InputAction/) | A game action, such as Jump or Open Bag, that its bindings press and release. |
| [InputBinding](classes/InputBinding/) | One key, gamepad button or UI button that presses its parent action. |
| [InputContext](classes/InputContext/) | A group of input actions that turns on and off together, with a priority over other groups. |
| [Part](classes/Part/) | A physical 3D primitive block, sphere, cylinder, cone, or wedge. |
| [ParticleEmitter](classes/ParticleEmitter/) | Sprays 20 spark particles a second out of a small sphere; a child entity of a part or a ParticleEffect. |
| [PointLight](classes/PointLight/) | A light source that emits illumination in all directions from a point. |
| [ScreenGui](classes/ScreenGui/) | Root 2D canvas container that renders UI elements directly onto the player's screen. |
| [ScrollingFrame](classes/ScrollingFrame/) | A container element with scrollable content clipped to its canvas boundary. |
| [Slider](classes/Slider/) | A draggable track control that lets the player select a stepped value or continuous range. |
| [Sound](classes/Sound/) | An audio emitter that plays sound clips either in 2D space or placed in 3D world space. |
| [SpawnLocation](classes/SpawnLocation/) | A platform where player characters spawn into the world. |
| [SpotLight](classes/SpotLight/) | A light source that projects illumination in a focused cone along its direction. |
| [SurfaceGui](classes/SurfaceGui/) | A 2D UI canvas mapped onto a face of its parent part. |
| [TextBox](classes/TextBox/) | An interactive editable single-line or multi-line text input field. |
| [TextButton](classes/TextButton/) | A clickable 2D button with label text, hover and press state changes, and click events. |
| [TextLabel](classes/TextLabel/) | A 2D element that renders non-interactive formatted text. |
| [Toggle](classes/Toggle/) | A two-state on/off switch control with an animated pill track and thumb knob. |

## Types

Values that calls take and return.

| Name | Summary |
| --- | --- |
| [AnimLayerRow](types/AnimLayerRow/) |  |
| [AnimLayers](types/AnimLayers/) |  |
| [AudioPlayAtOptions](types/AudioPlayAtOptions/) | AudioPlayAtOptions configures playback speed, distance attenuation, volume, mixer bus routing, and the receiving players for a one-shot Audio.PlayAt cue. |
| [AvatarAccessory](types/AvatarAccessory/) |  |
| [AvatarManifest](types/AvatarManifest/) |  |
| [ClientMessageOptions](types/ClientMessageOptions/) |  |
| [ClientMsg](types/ClientMsg/) | ClientMsg is an opaque handle returned by Net.ToClients that identifies a typed server-to-client message. |
| [CloudStore](types/CloudStore/) | CloudStore is a collection of records shared by every server of the game, opened with CloudStore.Open. |
| [Color](types/Color/) | Color is an immutable linear RGBA color value created with the Color constructors (Color.new, Color.fromRGB, Color.fromHex, Color.fromHSV) and constants (Color.White, Color.Black, Color.Transparent). |
| [ColorCurve](types/ColorCurve/) | ColorCurve is an immutable curve of Color values from time 0 to 1, created with ColorCurve.new or ColorCurve.linear. |
| [Column](types/Column/) | Column reads and writes one value per entity that a Query matches. |
| [Component](types/Component/) | Component is a typed component handle found in the Component namespace (such as Component.Body or Component.PathFollower) or returned by World.DefineComponent. |
| [ComponentHandle](types/ComponentHandle/) |  |
| [ComponentOptions](types/ComponentOptions/) | ComponentOptions configures replication scope, persistence, singleton storage, custom signals, relationship behavior, and editor hints on World.DefineComponent. |
| [ComponentSignal](types/ComponentSignal/) | ComponentSignal is a world-wide signal on a component handle, such as Component.User.Added, Component.User.Removed, or Component.Button.Clicked. |
| [Connection](types/Connection/) | Connection is a subscription returned by Signal:Connect, Signal:Once, Entity:On, World.On, or Net.On. |
| [ContentAsset](types/ContentAsset/) | ContentAsset is one downloaded asset in memory, returned by Content.Fetch. |
| [DeclaredSignal](types/DeclaredSignal/) | DeclaredSignal is a custom ComponentSignal declared through ComponentOptions.Signals on World.DefineComponent. |
| [DynamicImage](types/DynamicImage/) | DynamicImage is a client-only runtime RGBA texture handle created by DynamicImage.new. |
| [DynamicMesh](types/DynamicMesh/) | DynamicMesh is a client-only runtime mesh handle created by DynamicMesh.new. |
| [ExplodeOptions](types/ExplodeOptions/) | ExplodeOptions filters which entities Physics.Explode pushes and whether the blast impulse can break joints. |
| [FieldHint](types/FieldHint/) |  |
| [FrameStats](types/FrameStats/) | FrameStats reports how long each part of the engine took in the last frame, in seconds, and how much memory Luau uses, in bytes. |
| [HeardSound](types/HeardSound/) | HeardSound describes one acoustic stimulus returned by Hearing:Sounds on the server. |
| [Insets](types/Insets/) | Insets is an immutable four-edge offset in UI points, created with Insets.new, Insets.all, or Insets.Zero. |
| [KeybindChange](types/KeybindChange/) |  |
| [MaterialAudio](types/MaterialAudio/) | MaterialAudio configures footstep or impact sounds. |
| [MaterialEmission](types/MaterialEmission/) | MaterialEmission configures glow texture, color, and brightness. |
| [MaterialEntry](types/MaterialEntry/) | MaterialEntry is one entry from Materials.GetMaterials. |
| [MaterialPhysics](types/MaterialPhysics/) | MaterialPhysics configures density, friction, and bounce. |
| [MaterialSpec](types/MaterialSpec/) | MaterialSpec describes a material for Materials.DefineMaterial and Materials.GetMaterial. |
| [MaterialStuds](types/MaterialStuds/) | MaterialStuds configures top and bottom stud textures for "Stud" materials. |
| [MaterialSurface](types/MaterialSurface/) | MaterialSurface configures surface textures and shading multipliers. |
| [MaterialWater](types/MaterialWater/) | MaterialWater configures optics, foam, flow, and waves for "Water" materials. |
| [MoveOptions](types/MoveOptions/) | MoveOptions configures the coordinate frame used by Entity:MoveTo. |
| [NumberCurve](types/NumberCurve/) | NumberCurve is an immutable curve of numbers from time 0 to 1, created with NumberCurve.new or NumberCurve.linear. |
| [NumberRange](types/NumberRange/) | NumberRange is an immutable [Min, Max] interval from NumberRange.new. |
| [OperatorSpec](types/OperatorSpec/) | OperatorSpec is passed to plugin:Operator to configure an operator. |
| [OverlayItem](types/OverlayItem/) | OverlayItem describes one 3D viewport shape in a tool's Modal overlay list (up to 1,024 items), in Part's unscaled local frame. |
| [Pair](types/Pair/) | Pair is an entity relationship ("ChildOf", "Tag", or "WornBy") built with World.Pair and has no fields or methods. |
| [ParamSpec](types/ParamSpec/) | ParamSpec describes one parameter in OperatorSpec.Params. |
| [PlayerSpawnOptions](types/PlayerSpawnOptions/) | PlayerSpawnOptions configures where and from which prefab World.PlayerSpawner:Spawn creates a player's character. |
| [Plugin](types/Plugin/) | Plugin is the type of the plugin global, which registers a Studio plugin's operators, viewport tools, and Plugins tab buttons. |
| [PluginContext](types/PluginContext/) | PluginContext passes Studio's selection, snap steps, camera state, the seats of the edit session, and (inside Execute) Edit to Poll, Execute, and Modal. |
| [PluginEdit](types/PluginEdit/) | PluginEdit modifies the edit place inside an operator's Execute via ctx.Edit. |
| [PluginEvent](types/PluginEvent/) | PluginEvent describes one viewport input event passed to ToolSpec.Modal. |
| [PluginHit](types/PluginHit/) | PluginHit describes where a PluginEvent cursor ray hits an unlocked part within 1000 units. |
| [ProductReceipt](types/ProductReceipt/) | ProductReceipt describes a consumable purchase passed to Marketplace.HandlePurchase. |
| [Query](types/Query/) | Query matches entities that have every given component and Pair. |
| [QueryOptions](types/QueryOptions/) | QueryOptions filters colliders tested by Physics.Raycast, Physics.OverlapSphere, Physics.OverlapBox, and Physics.Spherecast. |
| [RaycastHit](types/RaycastHit/) | RaycastHit describes a hit from Physics.Raycast. |
| [Rect](types/Rect/) | Rect is an immutable 2D rectangle (minX, minY, maxX, maxY) in pixels, created with Rect.new. |
| [RibbonSpec](types/RibbonSpec/) | RibbonSpec configures a button group passed to plugin:Ribbon. |
| [Rotation](types/Rotation/) | Rotation is an immutable unit-quaternion 3D orientation created with the Rotation constructors (Rotation.fromEuler, Rotation.fromAxisAngle, Rotation.lookAt) and Rotation.Identity. |
| [ScopeCost](types/ScopeCost/) | ScopeCost reports custom scope timings recorded through Profiler.Begin, Profiler.End, and Profiler.Scope, returned by Profiler.Scopes. |
| [ScriptCost](types/ScriptCost/) | ScriptCost reports per-script callback timings from Profiler.Scripts. |
| [ServerMessageOptions](types/ServerMessageOptions/) |  |
| [ServerMsg](types/ServerMsg/) | ServerMsg is an opaque handle returned by Net.ToServer that identifies a typed client-to-server message. |
| [ShapecastHit](types/ShapecastHit/) | ShapecastHit describes one contact along a sweep from Physics.Spherecast, Physics.Boxcast, or Physics.Capsulecast. |
| [Signal](types/Signal/) | Signal runs functions when a service or object event fires, such as Chat.MessageSent, Input.Pressed, or tween.Finished. |
| [SortedCloudStore](types/SortedCloudStore/) | SortedCloudStore is a shared leaderboard of whole-number scores opened with CloudStore.OpenSorted; see CloudStore for request budgets. |
| [Store](types/Store/) | Store reads and writes per-key values in a local server save file opened with Store.Open; see Store for file paths. |
| [StyleBox](types/StyleBox/) | StyleBox is an immutable UI surface style created with StyleBox.new. |
| [SubscriptionStatus](types/SubscriptionStatus/) | SubscriptionStatus describes a player's subscription from Marketplace.GetSubscriptionStatus. |
| [SystemCost](types/SystemCost/) | SystemCost reports per-system callback timings from Profiler.Systems. |
| [ToolSpec](types/ToolSpec/) | ToolSpec configures a viewport tool passed to plugin:Tool. |
| [Touch](types/Touch/) |  |
| [Tween](types/Tween/) | Tween controls a running property animation from Tween.Play or Tween.Create; see Tween for tweenable types and options. |
| [UIVector](types/UIVector/) | UIVector is an immutable 2D UI coordinate combining fractional parent Scale and fixed Points, created with the UIVector constructors (UIVector.new, UIVector.fromScale, UIVector.fromPoints) and UIVector.Zero. |
| [vector](types/vector/) |  |
| [Vector2](types/Vector2/) | Vector2 is an immutable 2D vector created with the Vector2 constructor (Vector2.new) and constants (Vector2.Zero, Vector2.One, Vector2.XAxis, Vector2.YAxis). |

## Globals

Names every script can use without requiring anything.

| Name | Summary |
| --- | --- |
| [_G](_G/) | _G is a table that all server scripts, or all client scripts of one player, read and write. |
| [Color](Color/) | Color is an immutable linear RGBA color. |
| [ColorCurve](ColorCurve/) | ColorCurve creates an immutable curve of Color values over normalized time from 0 to 1, such as a particle color ramp over a particle's lifetime. |
| [Field](Field/) | Field builds typed field and signal parameter descriptors for World.DefineComponent and Net message definitions. |
| [Insets](Insets/) | Insets creates an immutable four-edge offset (Left, Top, Right, Bottom) used for UI padding, hit slop, safe areas, and nine-slice borders. |
| [NumberCurve](NumberCurve/) | NumberCurve creates an immutable curve of numbers over normalized time from 0 to 1, such as particle size or opacity over a particle's lifetime. |
| [NumberRange](NumberRange/) | NumberRange creates a range of numbers, such as a particle lifetime, where each particle picks its own value between the ends. |
| [Rect](Rect/) | Rect creates a 2D rectangle from the pixel positions of two corners. |
| [Rotation](Rotation/) | Rotation is an immutable unit-quaternion 3D orientation. |
| [Script](Script/) | Script holds script-instance helpers for the currently executing script. |
| [self](self/) | self is the entity that runs the script, usually the part the script is attached to. |
| [StyleBox](StyleBox/) | StyleBox creates an immutable visual style for UI panels, frames, and controls combining background color, border, corner radius, padding, and optional nine-slice image. |
| [UIVector](UIVector/) | UIVector is an immutable 2D UI coordinate combining fractional parent Scale (Vector2) and fixed Points (Vector2). |
| [Vector2](Vector2/) | Vector2 creates immutable 2D vectors for interface coordinates, anchors, and texture coordinates. |
| [Vector3](Vector3/) | Vector3 creates 3D vectors for positions, directions and sizes, in units. |

## Libraries

Tables of functions for building values and running code.

| Name | Summary |
| --- | --- |
| [DynamicImage](DynamicImage/) | DynamicImage is an image whose pixels a client script draws while the game runs, such as a paint canvas, a minimap or a crosshair. |
| [DynamicMesh](DynamicMesh/) | DynamicMesh builds a 3D shape from vertices and triangles while the game runs, such as generated terrain. |
| [Geometry](Geometry/) | Geometry provides polygon triangulation helpers. |
| [task](task/) | task runs functions later or in their own threads, and pauses the running thread. |

## Functions

Functions every script can call.

| Name | Summary |
| --- | --- |
| [print](print/) | print writes its arguments, separated by tabs, to Output and the in-game console (F9). |
| [warn](warn/) | warn writes its arguments to the output as a warning, like print. |

## Callbacks

Functions you define and the engine calls.

| Name | Summary |
| --- | --- |
| [PhysicsUpdate](PhysicsUpdate/) | PhysicsUpdate is a global function that the engine calls before every physics step with the step length in seconds, for code that pushes parts with forces. |
| [Update](Update/) | Update is a global function that the engine calls every frame with the seconds since the last frame. |

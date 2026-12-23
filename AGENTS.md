# Luduvo Project — Agent Guide & Documentation Index

This workspace is for building games on **Luduvo** (`luduvo.com`), a custom C++ UGC sandbox engine scripted in **Luau**. Because Luduvo is new and mostly outside LLM training data, **always verify APIs against the local documentation in `docs/` before writing Luau code.**

> **Do NOT guess Roblox APIs.** Luduvo uses Luau, but its engine API is **not** Roblox's. There is no `game:GetService(...)`, `Instance.new(...)`, `Workspace`, `RunService.Heartbeat`, or `RemoteEvent`.

## Core Luduvo Concepts (Quick Cheatsheet)

- **Entity-Component model:** Everything in a place is an `Entity` made of components (`Component.Position`, `Component.Collider`, `Component.Light`, `Component.Body`, `Component.Box`, etc.).
- **Spawning & Hierarchy:** Use `World.Spawn({...})` or `Prefabs.Spawn(...)`, then set `entity.Parent = World` (or another entity). Find entities with `World.Find("Path/To/Entity")`, `World.WaitFor(...)`, or `entity:Find(...)`.
- **Dot vs. Colon:**
  - Global services & libraries use **dot** syntax: `World.Find(...)`, `Players.Of(...)`, `Net.ToServer(...)`, `Physics.Raycast(...)`, `task.wait(...)`.
  - `Entity` & view methods use **colon** syntax: `self:On(...)`, `entity:Add(Component.Light)`, `entity:Has(...)`, `entity:Destroy()`, `character:SetState("Dead")`.
- **Script files & RunContext:** Scripts live in `scripts/`:
  - `*.server.luau` (or any non-client suffix) -> runs on the **server**.
  - `*.client.luau` -> runs on each **client**.
  - `self` is the `Entity` the script is attached to.
- **Frame loops:** Define global `function Update(dt: number)` or `function PhysicsUpdate(dt: number)` before the script's first yield (`task.wait`, `WaitFor`, etc.).
- **Networking:** Client-server communication uses the `Net` service (`docs/official/reference/Net.md`), not RemoteEvents.
- **Persistence:** Player/world persistence uses `CloudStore` / `Store` (`docs/official/reference/CloudStore.md`, `docs/official/reference/Store.md`).
- **UI:** 2D UI entities live under `World.Viewport.Screen` and use `Component.Box`, `UIOrder`, `UITextSource`, `UITextStyle`, `Background`, etc. Never mix 3D world and 2D UI components on one entity.
- **Type checking / LSP:** Luduvo Studio includes a built-in LSP (`127.0.0.1:6009`, or headless via `LuduvoEditor --headless path/to/project --lsp=0`).

## Where to Look in `docs/`

| Need | Location |
| --- | --- |
| **Start here (Manual)** | `docs/official/manual/` (`getting-started.md`, `scripting/first-script.md`, `scripting/events.md`, `scripting/instances.md`, `ui/interface.md`) |
| **Engine architecture** | `docs/official/manual/architecture/` (`lifecycle.md`, `replication.md`, `simulation.md`) & `manual/rendering/pipeline.md` |
| **Deep-dive guides** | `docs/official/reference/pages/` (`calling.md`, `components.md`, `component-views.md`, `authority.md`, `modules.md`, `character-abilities.md`, `character-tuning.md`, `input-entities.md`, `actions.md`, `particles.md`, `shaders.md`, `errors.md`, `language-server.md`, `editors.md`) |
| **Official API Reference (222 pages)** | `docs/official/reference/` (globals/services at root, `classes/` for class references, `types/` for type shapes) |
| **Exact Luau Type Definitions (`.d.luau`)** | `docs/types/globalTypes.luduvo.server.d.luau`, `docs/types/globalTypes.luduvo.client.d.luau`, `docs/types/globalTypes.luduvo.plugin.d.luau` |
| **Exposed Components & Prefabs list** | `docs/types/resources.luduvo.json` (361 components, 38 prefabs) & `docs/types/documentation.luduvo.json` |
| **Community scripting guides** | `docs/community/luduvo-scripting-docs/docs/` |
| **Luduvo Web API (OpenAPI)** | `docs/community/luduvo-api-reference/docs/` (`openapi.json`) |

## Agent Workflow Tips

1. **Search `.d.luau` files for exact signatures:** When unsure of a method signature, property name, or component field, grep `docs/types/globalTypes.luduvo.server.d.luau` or `docs/types/globalTypes.luduvo.client.d.luau`.
2. **Read the official reference page:** Every major global (`World`, `Players`, `Net`, `Physics`, `Input`, `Audio`, `Tween`, `CloudStore`, `Marketplace`, `Navigation`, `Csg`, etc.) has a dedicated Markdown file in `docs/official/reference/<Name>.md`.
3. **Refresh official docs anytime:** Run `python3 scripts/sync_official_docs.py` to pull the latest pages from `https://docs.luduvo.com/sitemap.xml`.

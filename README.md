<div align="center">

<img src="./assets/hero-banner.svg" alt="GAMEDEV-luduvo — Offline Luduvo documentation hub, Luau type definitions, and ODDWORKS game spec" width="100%" />

# GAMEDEV-luduvo

**Offline workspace for building games on [Luduvo](https://luduvo.com) — preloaded with 222 official doc pages, Luau type definitions, community references, and the ODDWORKS technical spec.**

<p align="center">
  <a href="#highlights"><img src="https://img.shields.io/badge/Docs_Mirror-222_Pages-10B981?style=for-the-badge&amp;labelColor=0B1320" alt="Docs Mirror: 222 Pages" /></a>
  <a href="#docs-lookup"><img src="https://img.shields.io/badge/Engine-Luduvo_Luau-38BDF8?style=for-the-badge&amp;labelColor=0B1320" alt="Engine: Luduvo Luau" /></a>
  <a href="#project-structure"><img src="https://img.shields.io/badge/Types-3_.d.luau_Defs-818CF8?style=for-the-badge&amp;labelColor=0B1320" alt="Types: 3 .d.luau Defs" /></a>
  <br />
  <a href="./ODDWORKS_SPEC.md"><img src="https://img.shields.io/badge/Spec-ODDWORKS_Draft-F59E0B?style=for-the-badge&amp;labelColor=0B1320" alt="Spec: ODDWORKS Draft" /></a>
  <a href="https://github.com/Otterdays/GAMEDEV-luduvo/stargazers"><img src="https://img.shields.io/github/stars/Otterdays/GAMEDEV-luduvo?style=for-the-badge&amp;labelColor=0B1320&amp;color=F59E0B&amp;logo=github&amp;logoColor=white" alt="GitHub Stars" /></a>
  <a href="https://github.com/Otterdays/GAMEDEV-luduvo/commits"><img src="https://img.shields.io/github/last-commit/Otterdays/GAMEDEV-luduvo?style=for-the-badge&amp;labelColor=0B1320&amp;color=38BDF8" alt="Last Commit" /></a>
</p>

<p align="center">
  <a href="#highlights">Highlights</a> &nbsp;·&nbsp;
  <a href="#how-it-works">How It Works</a> &nbsp;·&nbsp;
  <a href="#quick-start">Quick Start</a> &nbsp;·&nbsp;
  <a href="#docs-lookup">Docs Lookup</a> &nbsp;·&nbsp;
  <a href="#oddworks-spec">ODDWORKS Spec</a> &nbsp;·&nbsp;
  <a href="#project-structure">Structure</a>
</p>

</div>

---

## Highlights

Because Luduvo is a custom C++ UGC sandbox engine scripted in Luau (not Roblox), local ground-truth documentation keeps both humans and AI coding agents accurate.

| Capability | What's Included |
| :--- | :--- |
| **Official Docs Mirror** | Full offline snapshot of `docs.luduvo.com` — **222 Markdown pages** covering the manual, architecture, services, classes, and types. |
| **Exact Luau Type Defs** | Client, server, and plugin `.d.luau` definitions plus machine-readable component/prefab catalogs (`resources.luduvo.json`, `documentation.luduvo.json`). |
| **Agent-Ready Cheatsheet** | [`AGENTS.md`](./AGENTS.md) documents Luduvo vs. Roblox gotchas, dot-vs-colon rules, RunContext suffixes, and LSP connection details. |
| **Community References** | Mirrors of `luduvo-scripting-docs` (**120 Markdown pages**) and `luduvo-api-reference` (**13 files**, including `openapi.json`). |
| **One-Command Sync** | [`scripts/sync_official_docs.py`](./scripts/sync_official_docs.py) refreshes `docs/official/` directly from `https://docs.luduvo.com/sitemap.xml`. |
| **ODDWORKS Game Blueprint** | [`ODDWORKS_SPEC.md`](./ODDWORKS_SPEC.md) defines a co-op relic pawnshop + procedural rift extraction game with vertical slices. |

> [!IMPORTANT]
> **Luduvo ≠ Roblox.** Although Luduvo uses Luau, there is no `game:GetService(...)`, `Instance.new(...)`, `Workspace`, `RunService.Heartbeat`, or `RemoteEvent`. Always verify APIs in `docs/` before writing scripts.

---

## How It Works

```mermaid
flowchart LR
    A["docs.luduvo.com/sitemap.xml"] --> B["scripts/sync_official_docs.py"]
    B --> C["docs/official/ (222 .md)"]
    D["luduvo-devhub repos"] --> E["docs/types/ (.d.luau + .json)"]
    D --> F["docs/community/ (guides + OpenAPI)"]
    C --> G["AGENTS.md Index"]
    E --> G
    F --> G
    G --> H["ODDWORKS Game Dev & AI Agents"]
```

---

## Quick Start

Clone the repository and open it in your editor or AI coding agent:

```bash
git clone https://github.com/Otterdays/GAMEDEV-luduvo.git
cd GAMEDEV-luduvo
```

Refresh the official documentation mirror at any time (uses Python standard library only — zero pip installs):

```bash
python3 scripts/sync_official_docs.py
```

Search exact method signatures or component fields offline:

```bash
# Check server-side Luau definitions
grep -n "CloudStore" docs/types/globalTypes.luduvo.server.d.luau

# Check client-side Luau definitions
grep -n "Net" docs/types/globalTypes.luduvo.client.d.luau
```

<details>
<summary><strong>Luduvo Studio Built-In LSP</strong></summary>

From [`AGENTS.md`](./AGENTS.md), Luduvo Studio exposes a built-in Language Server:

- **Default endpoint:** `127.0.0.1:6009`
- **Headless mode:**

```bash
LuduvoEditor --headless path/to/project --lsp=0
```

</details>

---

## Docs Lookup

Use this table to jump straight to the right local reference:

| Need | Local Path |
| :--- | :--- |
| **Agent Cheatsheet & Gotchas** | [`AGENTS.md`](./AGENTS.md) |
| **Game Design & Tech Spec** | [`ODDWORKS_SPEC.md`](./ODDWORKS_SPEC.md) |
| **Community Scripting Guides** | [`docs/community/luduvo-scripting-docs/`](./docs/community/luduvo-scripting-docs/) |
| **Community Web API (OpenAPI)** | [`docs/community/luduvo-api-reference/`](./docs/community/luduvo-api-reference/) |
| **Official API Reference (222 pages)** | [`docs/official/reference/`](./docs/official/reference/) |
| **Official Manual & Architecture** | [`docs/official/manual/`](./docs/official/manual/) |
| **Luau `.d.luau` Type Definitions** | [`docs/types/`](./docs/types/) |

---

## ODDWORKS Spec

[`ODDWORKS_SPEC.md`](./ODDWORKS_SPEC.md) outlines **ODDWORKS** — a 1–4 player weird-relic pawnshop and procedural anomaly-rift extraction game designed for Luduvo's ECS stack:

- **Day Shift (Shop):** Display salvaged relics, appraise hidden mutations, serve NPC customers (`Navigation` + `PathFollower`), and upgrade your storefront.
- **Night Shift (Rift Run):** Enter a 3×3 modular rift grid, carry cursed relics with live hazards (*Siren Skull*, *Float Cube*, *Blink Idol*, *Greedy Magnet*, *Cold Lantern*), and extract before time expires.
- **Persistence & Networking:** Server-authoritative `Net` messages and `CloudStore` profiles/leaderboards.

---

## Project Structure

```text
GAMEDEV-luduvo/
├── assets/
│   └── hero-banner.svg                # GitHub-safe SVG hero banner
├── docs/
│   ├── community/
│   │   ├── luduvo-api-reference/      # Unofficial Luduvo web API reference (13 files)
│   │   └── luduvo-scripting-docs/     # Unofficial scripting docs & utilities (120 .md)
│   ├── official/
│   │   ├── manual/                    # Getting started, architecture, rendering, UI
│   │   ├── reference/                 # 222 Markdown pages (globals, classes, types)
│   │   ├── index.md                   # Official docs landing mirror
│   │   └── reference.md               # Official reference overview
│   └── types/
│       ├── documentation.luduvo.json       # Machine-readable API docs (1.8 MB)
│       ├── globalTypes.luduvo.client.d.luau # Client Luau type definitions
│       ├── globalTypes.luduvo.plugin.d.luau # Plugin Luau type definitions
│       ├── globalTypes.luduvo.server.d.luau # Server Luau type definitions
│       └── resources.luduvo.json           # Component & prefab catalog
├── scripts/
│   └── sync_official_docs.py          # Stdlib scraper syncing docs.luduvo.com
├── AGENTS.md                          # Agent cheatsheet & Luduvo vs. Roblox guide
├── ODDWORKS_SPEC.md                   # Game design & vertical-slice architecture spec
└── README.md                          # Repository overview
```

---

<div align="center">

<sub>Maintained by <a href="https://github.com/Otterdays">Otterdays</a> · Built for local-first Luduvo development &nbsp;·&nbsp; <a href="#gamedev-luduvo">Back to top ↑</a></sub>

</div>

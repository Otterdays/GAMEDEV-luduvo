# ODDWORKS — Game Design & Technical Specification (Luduvo)

> **Elevator Pitch:** Run a weird-relic pawnshop by day, raid chaotic procedural anomaly rifts by night—solo or with up to 4 friends.

---

## 1. Strategic Positioning (Why This Wins on Luduvo)

- **Alive at 1 CCU:** Quirky NPC customers visit your shop, browse shelves, react to cursed items, and haggle—so solo sessions feel bustling immediately.
- **Clip-Factory Co-op (2–4 players):** Every relic has a live anomaly hazard while carried (low-gravity, loud siren, random blink, loot magnet, slippery floor). Panic + teamwork = instant TikTok/YouTube Shorts virality.
- **Engine-Safe for Early Alpha:** Built on Luduvo's most stable ECS systems (`World.Spawn`, `Navigation`, `CloudStore`, `Net`, `Particles`, `Audio`, `Light`, `UI`), avoiding fragile multi-joint physics rigs.
- **Scales to 10,000+ CCU:** Expands naturally into shared **Market Street** hubs (walk into other players' shops), rare mutated relic trading/auctions, weekly Syndicate leaderboards (`CloudStore.OpenSorted`), and seasonal rift biomes.

---

## 2. Core Gameplay Loop

### Phase A: Day Shift — The Shop (60–120s, or player-triggered)
1. **Unpack & Display:** Place salvaged relics from your backroom crate onto shop pedestals/shelves.
2. **Appraise & Price:** Optional quick appraisal reveals hidden **Mutation** traits (e.g., *Glitched*, *Whispering*, *Golden*, *Volatile*) that multiply value.
3. **Serve NPC Customers:** AI shoppers (`Navigation` + `PathFollower`) enter the storefront, walk to pedestals, emote/bubble-react (`BillboardGui`), and bring items to the register.
4. **Upgrade:** Spend earned **OddCoins** (soft currency) on bigger shelves, faster appraisal desk, flashlight/carry upgrades, or shop cosmetics.

### Phase B: Night Shift — The Rift Run (180s timer, extract early anytime)
1. **Enter the Backroom Rift:** Step through the glowing backroom portal (solo or party of up to 4).
2. **Explore Procedural Rooms:** Server spawns a compact grid of modular rift rooms (`Prefabs.Spawn` / `World.Spawn`) with loot pedestals, locked vaults, and ambient lighting (`Light`, `Fog`, `Particles`, `Audio`).
3. **Carry Cursed Relics:** Each player carries 1–2 relics (upgradeable to 3). While held, each relic activates its **Carry Hazard**:
   - *Siren Skull* — Emits periodic pulse audio + red flare that draws stalker patrols.
   - *Float Cube* — Cuts carrier gravity; makes jumps floaty and chaotic.
   - *Blink Idol* — Teleports carrier 6–10 units in look direction every 12s with a 1.5s warning cue.
   - *Greedy Magnet* — Pulls loose props and nearby coins toward carrier, slowing walk speed.
   - *Cold Lantern* — Dims nearby lights unless carrier keeps moving.
4. **Survive & Extract:** As the timer drops, lights flicker and a simple stalker hazard (`Navigation` + `Vision` / `Hearing`) patrols hallways. Reach the return portal before time expires—or drop loot and run. Anything carried through the portal goes straight into your backroom crate.

---

## 3. Progression & Retention Hooks

- **Shop Tiers (1–5):** Small Back-Alley Stall → Curio Corner → Grand Odditorium → Rift Emporium → Syndicate Vault.
- **Relic Compendium (Collection):** 24 launch relics × 5 mutation variants = 120 discovery entries with milestone rewards.
- **Daily Shift Contracts:** 3 quick daily goals (e.g., *"Sell 3 Volatile relics"*, *"Extract with 2+ relics in one run"*, *"Earn 500 OddCoins"*) tracked in `CloudStore`.
- **Weekly Syndicate Board:** `CloudStore.OpenSorted("oddworks_weekly_revenue")` ranks top shopkeepers each week for cosmetic titles/banners.

---

## 4. Monetization (Non-P2W, Ready for 2027 Cashouts)

All purchases go through `Marketplace.PromptPurchase` and server-side `Marketplace.OwnsProduct` / receipt validation:
- **Durable Passes (`"Durable"`):**
  - *VIP Shopkeeper Pack* — Neon storefront theme, custom register VFX, golden name badge, +1 cosmetic pet appraiser.
  - *Extra Shop Save Slot* — Build and switch between multiple shop layouts.
- **Cosmetic Packs (`"Durable"` / `"Consumable"`):**
  - Shop decor themes (*Victorian Occult*, *Cyber Pawn*, *Cozy Cabin*), employee outfits, custom rift portal colors/particles, register jingles.
- **Optional Subscription (`"Subscription"`):**
  - *Syndicate Club* — Monthly exclusive cosmetic relic display case, seasonal outfit, and badge.
- **Hard Rule:** Zero paid stat boosts, zero paid lootboxes, zero pay-to-extract revives.

---

## 5. Luduvo Technical Architecture

### Folder & Script Layout (`scripts/`)
All shared modules live under `scripts/shared/` (client-readable). Server-only modules use `.server.luau` so clients cannot download or `require` them.

```text
scripts/
├── autorun/
│   ├── ServerBootstrap.server.luau   # Initializes stores, Net handlers, shop plots, rift pool
│   └── ClientBootstrap.client.luau   # Initializes HUD, interaction prompts, local VFX/SFX
├── shared/
│   ├── NetMessages.luau              # Net.ToServer / Net.ToClients typed declarations
│   ├── RelicCatalog.luau             # Static relic definitions, base values, hazard IDs
│   ├── MutationCatalog.luau          # Mutation multipliers, colors, particle configs
│   └── ShopUpgrades.luau             # Upgrade costs, pedestal limits, carry capacity
├── server/
│   ├── ProfileService.server.luau    # CloudStore ("oddworks_profiles") load/save/autosave
│   ├── EconomyService.server.luau    # Server-authoritative OddCoins, sales, upgrades
│   ├── ShopService.server.luau       # Plot assignment, pedestal placement, NPC shopper AI
│   ├── RiftService.server.luau       # Procedural room assembly, relic spawning, timer, extraction
│   ├── HazardService.server.luau     # Server-authoritative carry hazard ticks & stalker AI
│   └── MarketService.server.luau     # Marketplace receipt/ownership verification
└── client/
    ├── HudController.client.luau     # World.Viewport.Screen UI (coins, shift phase, timer, inventory)
    ├── InteractController.client.luau# Prompt targeting, pickup/drop/place input via InputAction
    └── EffectsController.client.luau # Local relic hazard cues (screen tint, audio, particles)
```

### Key Luduvo API Mapping
- **Networking (`Net`):**
  - `Net.ToServer`: `RequestPlaceRelic`, `RequestStartRift`, `RequestPickupRelic`, `RequestDropRelic`, `RequestBuyUpgrade`, `RequestCheckoutNpc`.
  - `Net.ToClients`: `ProfileSynced`, `ShiftStateChanged`, `RelicHazardCue`, `SaleCompleted`, `ToastMessage`.
- **Persistence (`CloudStore`):**
  - `CloudStore.Open("oddworks_profiles")` — Keyed by `tostring(user.Id)`. Stores `{ version, coins, shopTier, upgrades, inventory, compendium, cosmetics, dailyContracts }`. Budget-safe: load on `Component.User.Added`, save on major transactions (debounced), periodic autosave every 90s, and on leave.
  - `CloudStore.OpenSorted("oddworks_weekly_revenue")` — Weekly leaderboard.
- **Entities & Components:**
  - Relics: `World.Spawn` / `Prefabs.Spawn` with `Component.Position`, `Component.Collider`, `Component.Light`, `Component.ParticleEmitter`.
  - NPCs & Stalker: `Navigation` + `PathFollower`, plus `Vision` / `Hearing` for rift stalker detection.
  - UI: 2D entities under `World.Viewport.Screen` using `Component.Box`, `UIOrder`, `Background`, `UITextSource`, `UITextStyle`.

---

## 6. Vertical-Slice Build Plan (Ship Fast, Playtest Every Slice)

Each slice is independently playable in Luduvo Studio (`Play` / F5, 1–4 players):

### Slice 1 — Core Shop & Relic Loop (Solo Playable)
- Static starter shop with 4 pedestals, 1 backroom crate, 1 checkout counter.
- 5 starter relics in `RelicCatalog.luau` with `Interact` pickup/place.
- Basic NPC shopper spawns, walks to a stocked pedestal (`Navigation`), picks an item, walks to register, pays OddCoins.
- Minimal HUD showing OddCoins and held item.

### Slice 2 — The Rift Run (Extraction + Hazards)
- Backroom portal teleports player (or party) into a 3×3 modular procedural rift grid.
- Spawns 6–10 relics with random mutations + 3 live Carry Hazards (*Siren Skull*, *Float Cube*, *Blink Idol*).
- 180s countdown timer, flickering lights, return portal extraction into backroom crate.

### Slice 3 — Stalker AI, Juice & Persistence
- Add 1 patrolling rift stalker using `Navigation` + `Hearing` (reacts to *Siren Skull* and sprinting).
- Add `CloudStore` profile save/load, 3 shop upgrades (more pedestals, carry slot, flashlight), and sound/particle polish.

### Slice 4 — Co-op Polish, Compendium & Monetization
- Multi-player shop visits (Market Street with 4–8 plots per server).
- Relic Compendium UI + Daily Shift Contracts + Weekly Syndicate leaderboard.
- `Marketplace` integration for cosmetic shop themes and VIP pack.

---

## 7. Open Decisions Before Coding Slice 1

1. **Art Style:** Stylized low-poly / blocky cozy-spooky (fastest to build with Luduvo parts + custom materials/lights) vs. imported meshes.
2. **Solo vs. Shared Shop:** Does each player own their own shop plot on Market Street (recommended—scales cleanly to multiplayer hubs), or do all players share one co-op shop?
3. **Target Session Length:** Snappy 2-minute rift runs (arcade pace) vs. 4-minute tension runs (more *Lethal Company* pacing).

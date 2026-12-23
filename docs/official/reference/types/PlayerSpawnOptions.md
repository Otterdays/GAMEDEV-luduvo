<!-- Source: https://docs.luduvo.com/reference/types/PlayerSpawnOptions/ -->

# PlayerSpawnOptions

Type

PlayerSpawnOptions configures where and from which prefab [`World.PlayerSpawner:Spawn`](../../PlayerSpawner/#Spawn) creates a player's character.

## At
Field

```luau
At: Entity?
```

At is an optional entity whose world position and rotation place the spawned character. When omitted, PlayerSpawner picks a spawn point from the place.

## Prefab
Field

```luau
Prefab: string?
```

Prefab is an optional prefab name to spawn instead of [`World.PlayerSpawner.CharacterPrefab`](../../PlayerSpawner/#CharacterPrefab).

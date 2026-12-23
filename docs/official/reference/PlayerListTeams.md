<!-- Source: https://docs.luduvo.com/reference/PlayerListTeams/ -->

# PlayerListTeams

Class · client scripts

PlayerListTeams is the client singleton at [`World.PlayerListTeams`](../World/#PlayerListTeams) listing the teams shown in the player list in parallel arrays.

> **Example**

```luau
-- Client script.
local teams = World.PlayerListTeams
for i, name in teams.Names do
    print(teams.Ids[i], name, teams.Colors[i])
end
```

## Ids
PropertyClient onlyRead only

```luau
Ids: { number }
```

Ids lists the integer team identifiers matching [Names](#Names) and [Colors](#Colors).

## Names
PropertyClient onlyRead only

```luau
Names: { string }
```

Names lists the display names of each team in the player list.

## Colors
PropertyClient onlyRead only

```luau
Colors: { Color }
```

Colors lists the [`Color`](../types/Color/) assigned to each team.

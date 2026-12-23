<!-- Source: https://docs.luduvo.com/reference/PlayerListBoard/ -->

# PlayerListBoard

Class · client scripts

PlayerListBoard is the client singleton at [`World.PlayerListBoard`](../World/#PlayerListBoard) describing the active leaderboard columns and sort order generated from components declared with the `PlayerList` option.

> **Example**

```luau
-- Client script.
local board = World.PlayerListBoard
print(#board.Columns, board.Generation)
```

## Columns
PropertyClient onlyRead only

```luau
Columns: { string }
```

Columns is the ordered list of display column headers shown in the player list.

## Cells
PropertyClient onlyRead only

```luau
Cells: { number }
```

Cells maps each displayed column index to its underlying stat cell slot index.

## RankSlots
PropertyClient onlyRead only

```luau
RankSlots: { number }
```

RankSlots lists the stat cell slot indices used to rank players in priority order.

## RankDesc
PropertyClient onlyRead only

```luau
RankDesc: { boolean }
```

RankDesc parallels [RankSlots](#RankSlots); true sorts that slot in descending order and false sorts in ascending order.

## Generation
PropertyClient onlyRead only

```luau
Generation: number
```

Generation increments each time the board layout or sort specification changes.

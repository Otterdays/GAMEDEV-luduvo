<!-- Source: https://docs.luduvo.com/reference/types/ProductReceipt/ -->

# ProductReceipt

Type

ProductReceipt describes a consumable purchase passed to [`Marketplace.HandlePurchase`](../../Marketplace/#HandlePurchase).

## PurchaseId
Field

```luau
PurchaseId: string
```

PurchaseId is the unique purchase identifier string.

## Player
Field

```luau
Player: Entity
```

Player is the buyer's player entity.

## UserId
Field

```luau
UserId: number
```

UserId is the buyer's user ID.

## ProductId
Field

```luau
ProductId: number
```

ProductId is the bought developer product ID.

## Price
Field

```luau
Price: number
```

Price is the price paid in Lunes (`0` in Studio Play).

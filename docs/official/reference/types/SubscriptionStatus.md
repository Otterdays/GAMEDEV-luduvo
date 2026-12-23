<!-- Source: https://docs.luduvo.com/reference/types/SubscriptionStatus/ -->

# SubscriptionStatus

Type

SubscriptionStatus describes a player's subscription from [`Marketplace.GetSubscriptionStatus`](../../Marketplace/#GetSubscriptionStatus).

## Active
Field

```luau
Active: boolean
```

Active is `true` while the player has an active subscription to the product.

## CurrentPeriodEnd
Field

```luau
CurrentPeriodEnd: number?
```

CurrentPeriodEnd is the UTC Unix timestamp in seconds when the paid period ends, or `nil` when `Active` is `false`.

## CancelAtPeriodEnd
Field

```luau
CancelAtPeriodEnd: boolean
```

CancelAtPeriodEnd is `true` when `Active` is `true` and renewal was canceled.

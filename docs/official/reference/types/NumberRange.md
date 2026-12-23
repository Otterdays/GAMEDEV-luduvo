<!-- Source: https://docs.luduvo.com/reference/types/NumberRange/ -->

# NumberRange

Type

NumberRange is an immutable `[Min, Max]` interval from [`NumberRange.new`](../../NumberRange/#new).

> **Example**

```luau
-- Server script in a part.
local lifetime = NumberRange.new(2, 5)
print(lifetime.Max - lifetime.Min) -- prints 3
```

## Min
Field

```luau
Min: number
```

Min is the lower bound.

## Max
Field

```luau
Max: number
```

Max is the upper bound, at least `Min`.

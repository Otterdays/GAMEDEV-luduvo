<!-- Source: https://docs.luduvo.com/reference/Exposure/ -->

# Exposure

Class · server and client scripts

Exposure sets the lower and upper exposure value bounds for automatic exposure. Access it through [`World.Exposure`](../World/#Exposure).

> **Example**

```luau
-- Server script.
World.Exposure.MinEV = 1
World.Exposure.MaxEV = 14
```

## MinEV
Property

```luau
MinEV: number
```

MinEV is the lowest exposure value, from -6 to 20, that automatic exposure uses, preventing night scenes and dark rooms from over-brightening.

**Default** `0`

## MaxEV
Property

```luau
MaxEV: number
```

MaxEV is the highest exposure value, from -6 to 20, that automatic exposure uses, preventing bright sunlight from over-darkening the frame.

**Default** `16`

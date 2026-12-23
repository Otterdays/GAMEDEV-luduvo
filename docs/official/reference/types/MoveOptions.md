<!-- Source: https://docs.luduvo.com/reference/types/MoveOptions/ -->

# MoveOptions

Type

MoveOptions configures the coordinate frame used by [`Entity:MoveTo`](../../Entity/#MoveTo).

## RelativeTo
Field

```luau
RelativeTo: ("World" | "Parent")?
```

RelativeTo is `"World"` (the default) to interpret `position` and `rotation` in world space, or `"Parent"` to interpret them relative to the entity's parent.

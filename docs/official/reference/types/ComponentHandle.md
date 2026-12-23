<!-- Source: https://docs.luduvo.com/reference/types/ComponentHandle/ -->

# ComponentHandle

Type

```luau
declare extern type ComponentHandle with
    read Added: Signal<(entity: Entity) -> ()>
    read Removed: Signal<(entity: Entity) -> ()>
end
```

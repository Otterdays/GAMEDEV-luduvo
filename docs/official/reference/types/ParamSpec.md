<!-- Source: https://docs.luduvo.com/reference/types/ParamSpec/ -->

# ParamSpec

Type

ParamSpec describes one parameter in [`OperatorSpec.Params`](../OperatorSpec/#Params).

## Name
Field

```luau
Name: string
```

Name is the key in `Execute`'s `params` table and in `Name=value` command arguments.

## Type
Field

```luau
Type: "number" | "integer" | "boolean" | "string" | "enum" | "Vector3" | "instance" | "instances"
```

Type is `"number"`, `"integer"`, `"boolean"`, `"string"`, `"enum"`, `"Vector3"`, `"instance"`, or `"instances"`.

## Label
Field

```luau
Label: string?
```

Label is the display name, or `nil` to use `Name`.

## Hidden
Field

```luau
Hidden: boolean?
```

Hidden omits the parameter from an operator prefab's prefilled fields when `true`.

## From
Field

```luau
From: "Selection"?
```

From is `"Selection"` to fill an omitted `"instance"` or `"instances"` parameter from Studio's selection, or `nil`.

## Default
Field

```luau
Default: (number | boolean | string)?
```

Default is the fallback number, boolean, string, or `vector` when a call omits the parameter, or `nil`. `"MoveIncrement"` and `"RotateIncrement"` use Studio's snap steps at call time.

## Labels
Field

```luau
Labels: {string}?
```

Labels lists up to 64 choice strings for an `"enum"` parameter.

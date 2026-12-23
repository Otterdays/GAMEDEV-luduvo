<!-- Source: https://docs.luduvo.com/reference/types/AvatarManifest/ -->

# AvatarManifest

Type

```luau
type AvatarManifest = {
    UserId: number,
    Body: { [string]: string },
    BodyColors: { [string]: vector },
    Face: string?,
    Shirt: string?,
    Pants: string?,
    Accessories: { AvatarAccessory },
}
```

<!-- Source: https://docs.luduvo.com/reference/types/DynamicImage/ -->

# DynamicImage

Type

DynamicImage is a client-only runtime RGBA texture handle created by [`DynamicImage.new`](../../DynamicImage/#new). Assign [Asset](#Asset) to a UI `Image`, `Decal`, or material texture property to display it.

## Size
Field

```luau
Size: Vector2
```

Size is the image width and height in pixels as a [`Vector2`](../Vector2/).

## Asset
Field

```luau
Asset: string?
```

Asset is the local texture asset id string for this image, or nil after [Destroy](#Destroy).

## Clear
Method

```luau
Clear(color: Color?) -> ()
```

Clear fills the entire image with `color`, or transparent black when omitted.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(64, 64))
img:Clear(Color.fromRGB(24, 32, 48))
```

## SetPixel
Method

```luau
SetPixel(position: Vector2, color: Color) -> ()
```

SetPixel sets the pixel at `position` to `color`.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(16, 16))
img:SetPixel(Vector2.new(4, 4), Color.White)
```

## GetPixel
Method

```luau
GetPixel(position: Vector2) -> Color
```

GetPixel returns the [`Color`](../Color/) of the pixel at `position`.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(16, 16))
img:SetPixel(Vector2.new(0, 0), Color.White)
print(img:GetPixel(Vector2.new(0, 0)).R)
```

## FillRect
Method

```luau
FillRect(position: Vector2, size: Vector2, color: Color, options: DrawOptions?) -> ()
```

FillRect fills a rectangle at `position` of `size` pixels with `color`. Pass optional `DrawOptions` (`{ Blend = true }`) to alpha-blend instead of overwrite.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(64, 64))
img:FillRect(Vector2.new(8, 8), Vector2.new(24, 16), Color.fromRGB(255, 80, 60))
```

## DrawLine
Method

```luau
DrawLine(from: Vector2, to: Vector2, thickness: number, color: Color, options: DrawOptions?) -> ()
```

DrawLine draws a line segment from `from` to `to` with pixel `thickness` and `color`, with optional alpha blending via `options`.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(64, 64))
img:DrawLine(Vector2.new(0, 0), Vector2.new(63, 63), 2, Color.White)
```

## DrawCircle
Method

```luau
DrawCircle(center: Vector2, radius: number, color: Color, options: DrawOptions?) -> ()
```

DrawCircle fills a circle centered at `center` with pixel `radius` and `color`, with optional alpha blending via `options`.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(64, 64))
img:DrawCircle(Vector2.new(32, 32), 16, Color.fromRGB(80, 180, 255))
```

## Blit
Method

```luau
Blit(source: DynamicImage, options: BlitOptions?) -> ()
```

Blit copies pixels from `source` into this image, positioned, cropped, and optionally alpha-blended using `options`.

> **Example**

```luau
-- Client script.
local dst = DynamicImage.new(Vector2.new(64, 64))
local src = DynamicImage.new(Vector2.new(16, 16))
src:Clear(Color.White)
dst:Blit(src, { Position = Vector2.new(8, 8) })
```

## WritePixels
Method

```luau
WritePixels(data: buffer, region: PixelRegion?) -> ()
```

WritePixels uploads packed 8-bit RGBA pixels from `data` into the whole image or the optional `PixelRegion`.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(2, 2))
local buf = buffer.create(2 * 2 * 4)
img:WritePixels(buf)
```

## ReadPixels
Method

```luau
ReadPixels(region: PixelRegion?, into: buffer?) -> buffer
```

ReadPixels copies packed 8-bit RGBA pixels from the whole image or optional `PixelRegion` into a new buffer (or into `into` when given) and returns it.

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(2, 2))
local pixels = img:ReadPixels()
print(buffer.len(pixels))
```

## Destroy
Method

```luau
Destroy() -> ()
```

Destroy frees the GPU and CPU image memory and invalidates [Asset](#Asset).

> **Example**

```luau
-- Client script.
local img = DynamicImage.new(Vector2.new(16, 16))
img:Destroy()
```

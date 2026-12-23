<!-- Source: https://docs.luduvo.com/reference/UIPlot/ -->

# UIPlot

Class · server and client scripts

UIPlot draws a rolling line or bar graph inside a 2D interface element. Append samples from client scripts with [Push](#Push).

## PlotColor
Property

```luau
PlotColor: Color
```

PlotColor is the [`Color`](../types/Color/) used to draw plot lines or bars.

**Default** `Color.new(0.23, 0.51, 0.96)`

## PlotTransparency
Property

```luau
PlotTransparency: number
```

PlotTransparency is the transparency of the plot lines or bars, from 0 (opaque) to 1 (invisible).

**Default** `0`

## PlotType
Property

```luau
PlotType: PlotKind
```

PlotType selects how samples render: `"Lines"` connects adjacent points and `"Bars"` draws vertical bars from zero.

**Default** `"Lines"`

## SampleCount
Property

```luau
SampleCount: number
```

SampleCount is the ring-buffer capacity across the plot width, from 1 to 128. When full, [Push](#Push) drops the oldest sample.

**Default** `60`

## ScaleMin
Property

```luau
ScaleMin: number
```

ScaleMin is the value mapped to the bottom edge. When at or above [ScaleMax](#ScaleMax), the plot auto-scales to its live samples.

**Default** `0`

## ScaleMax
Property

```luau
ScaleMax: number
```

ScaleMax is the value mapped to the top edge. When at or below [ScaleMin](#ScaleMin), the plot auto-scales to its live samples.

**Default** `0`

## Push
MethodClient only

```luau
Push(value: number) -> ()
```

Push appends one numeric sample `value` to the plot ring buffer on the client.

> **Example**

```luau
-- Client script: plot frame rate.
local screen = World.Spawn({ UIRoot = true })
screen.Parent = World.Viewport.Screen
local plot = World.Spawn({ Box = {}, Panel = {}, UIPlot = {} })
plot.Parent = screen

function Update(dt: number)
    local view = plot.UIPlot
    if view and dt > 0 then
        view:Push(1 / dt)
    end
end
```

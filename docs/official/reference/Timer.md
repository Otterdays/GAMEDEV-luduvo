<!-- Source: https://docs.luduvo.com/reference/Timer/ -->

# Timer

Class · server and client scripts

Timer counts down on the simulation clock and fires [`Component.Timer.Finished`](#Finished) each time it reaches zero. Pair it with tag components `TimerAutostart`, `TimerOneShot`, and `TimerPaused` as needed.

> **Example**

```luau
-- Server script in a part: chime 3 times, 1 second apart.
local timer = self:Add(Component.Timer)
local count = 0
self:On(Component.Timer.Finished, function()
    count += 1
    print("chime", count)
    if count == 3 then
        timer:Stop()
    end
end)
timer:Start(1)
```

## WaitTime
Property

```luau
WaitTime: number
```

WaitTime is how many seconds each countdown runs. Setting it affects the next countdown started with [Start](#Start) or loop repeat.

**Default** `1`

## TimeLeft
PropertyRead only

```luau
TimeLeft: number
```

TimeLeft is the number of seconds remaining on the active countdown, or 0 when stopped.

**Default** `0`

## Start
Method

```luau
Start(seconds: number?) -> ()
```

Start starts or restarts the countdown from `seconds` (updating [WaitTime](#WaitTime) when given), or from the current [WaitTime](#WaitTime) when omitted.

> **Example**

```luau
-- Server script.
local e = World.Spawn({ Timer = { WaitTime = 5 } })
if e.Timer then
    e.Timer:Start(10)
    print(e.Timer.TimeLeft)
end
```

## Pause
Method

```luau
Pause() -> ()
```

Pause suspends an active countdown while preserving [TimeLeft](#TimeLeft).

> **Example**

```luau
-- Server script.
local e = World.Spawn({ Timer = {} })
if e.Timer then
    e.Timer:Start(10)
    e.Timer:Pause()
end
```

## Resume
Method

```luau
Resume() -> ()
```

Resume continues a paused countdown from its saved [TimeLeft](#TimeLeft).

> **Example**

```luau
-- Server script.
local e = World.Spawn({ Timer = {} })
if e.Timer then
    e.Timer:Start(10)
    e.Timer:Pause()
    e.Timer:Resume()
end
```

## Stop
Method

```luau
Stop() -> ()
```

Stop halts the countdown and clears running state without firing [Finished](#Finished).

> **Example**

```luau
-- Server script.
local e = World.Spawn({ Timer = {} })
if e.Timer then
    e.Timer:Start(10)
    e.Timer:Stop()
end
```

## Finished
PropertyRead only

```luau
Finished: ComponentSignal<>
```

Finished fires with no arguments each time the countdown reaches zero. Without `TimerOneShot`, the timer restarts automatically.

> **Example**

```luau
-- Server script.
local e = World.Spawn({ Timer = { WaitTime = 0.5 }, TimerOneShot = true })
e:On(Component.Timer.Finished, function()
    print("timer finished")
end)
if e.Timer then
    e.Timer:Start()
end
```

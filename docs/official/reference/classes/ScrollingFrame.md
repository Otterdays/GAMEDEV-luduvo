<!-- Source: https://docs.luduvo.com/reference/classes/ScrollingFrame/ -->

# ScrollingFrame

Object · UI

A container element with scrollable content clipped to its canvas boundary.

## Components

A new ScrollingFrame starts with these components.

| Component | About |
| --- | --- |
| [Box](../../Box/) |  |
| [UIOrder](../../Entity/#UIOrder) | Draw and list order among siblings |
| [Panel](../../Entity/#Panel) | Filled rectangle background; the plate behind every Gui |
| [Border](../../Entity/#Border) | Border line around the plate of this Gui |
| [UICorner](../../Entity/#UICorner) | Rounds the corners of the plate and the stroke |
| [UIClips](../../Entity/#UIClips) | Scissors the descendants to this entity's rect |
| [ScrollFrame](../../Entity/#ScrollFrame) | Clips the children and moves them with the wheel; a zero canvas takes the extent of a vertical list layout |
| [UIScrollBar](../../Entity/#UIScrollBar) | Draws a scroll bar whose thumb the player drags from Min to Max minus Page |
| [UIScrollBarValue](../../Entity/#UIScrollBarValue) | The value a scroll bar holds; a drag writes these four bytes and never the range |
| [UIScrollFollowing](../../Entity/#UIScrollFollowing) | Keeps a scrolling frame at its end as the canvas grows |
| [UIListClipper](../../UIListClipper/) |  |
| `UIHidden` |  |
| [UIDisabled](../../Entity/#UIDisabled) | Draws the control dim and refuses the pointer and the key; absent means usable |
| [UITransform](../../Entity/#UITransform) | Turns and scales the element and its children after layout; the pointer follows the turned shape |

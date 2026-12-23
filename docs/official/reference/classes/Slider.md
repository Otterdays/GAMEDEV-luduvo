<!-- Source: https://docs.luduvo.com/reference/classes/Slider/ -->

# Slider

Object · UI

A draggable track control that lets the player select a stepped value or continuous range.

## Components

A new Slider starts with these components.

| Component | About |
| --- | --- |
| [Box](../../Box/) |  |
| [UIOrder](../../Entity/#UIOrder) | Draw and list order among siblings |
| [UISlider](../../Entity/#UISlider) | A stepped track the player drags; the value is a place in a list, never a free number |
| [UISliderState](../../Entity/#UISliderState) | The place a slider holds; a drag writes these two bytes and never the style |
| [UISliderRange](../../Entity/#UISliderRange) | Adds an upper thumb, so the slider picks a low and a high place |
| [UISliderTicks](../../Entity/#UISliderTicks) | Draws a notch across the track at every step, under the thumb |
| [UISliderArt](../../Entity/#UISliderArt) | Paints the track, the fill and the thumb of the slider with textures |
| [UISliderFormat](../../Entity/#UISliderFormat) | Draws the slider value over the track in this format |
| [UIFloatSlider](../../Entity/#UIFloatSlider) | A slider whose value moves freely from Min to Max |
| [UIFloatSliderValue](../../Entity/#UIFloatSliderValue) | The value a float slider holds; a drag writes these four bytes and never the range |
| `UIHidden` |  |
| [UIDisabled](../../Entity/#UIDisabled) | Draws the control dim and refuses the pointer and the key; absent means usable |
| [UITransform](../../Entity/#UITransform) | Turns and scales the element and its children after layout; the pointer follows the turned shape |

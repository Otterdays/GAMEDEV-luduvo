<!-- Source: https://docs.luduvo.com/manual/getting-started/ -->

# Getting started

A Luduvo game is a **place**: one world of [entities](../scripting/instances/) such as parts, lights and interface elements, the scripts that give them behavior, and environment settings such as the sky and the sun. A game server runs the place, and players join that server. In Luduvo Studio, you create a place, build a little of it and play it.

## Create a project

Studio keeps each place in a project folder on your computer. The folder holds the place, its scripts under `scripts/` and its imported assets under `assets/`.

1. Open Luduvo Studio.
2. Choose **File > New Project...** (Ctrl+N).
3. Enter a **Project name**, pick a **Template** and a **Location**, then click **Create**.

The **Luduvo (recommended)** template starts with:

- `Baseplate` is a 512 by 512 unit slab just below the origin. It is anchored and locked, so it stays put and gives falling parts a floor.
- `SpawnPad1` is a spawn location where player characters appear.
- `Sun`, `Environment` and `Clouds` set the light and sky.
- `Platform` is a folder with the platform features every player expects, such as the menu, chat, the player list and the player spawner.

The **Empty** template has only the baseplate, a spawn location and the player spawner. A place needs the platform **Menu** before it can be [published](../publishing/).

## Find your way around Studio

The ribbon at the top has the **Home**, **Model**, **Test** and **View** tabs. Below it, the main panels are:

- **Viewport** is the 3D view of the place.
- **Outliner** shows the tree of every entity in the place. Selecting an entity here selects it in the viewport.
- **Properties** shows the fields of the selected entity, such as `Position`, `Size`, `Color` and `Anchored`. Editing a field changes the entity at once.
- **Output** shows messages from Studio and from your scripts.
- **Assets** lists the files in the project.

The **View** tab shows or hides each panel.

## Move the camera

- Hold the right mouse button and move the mouse to look around.
- Press W, A, S and D to fly, E to rise and Q to sink. Hold Shift to fly slower.
- Scroll the mouse wheel to zoom toward the pointer. While you hold the right mouse button and fly, the wheel changes the flying speed instead.
- Hold the middle mouse button and drag to pan.
- Press F to focus the camera on the selection.

## Add and arrange parts

To add a part, open **Home > Add** and pick **Block**, **Sphere**, **Cylinder**, **Cone** or **Wedge**. The same menu adds empty entities, folders, the sun and sky, and platform features.

Select a part, then pick a tool in the **Home** tab:

| Tool | Key | What it does |
| --- | --- | --- |
| Select | 1 | Selects entities without changing them. |
| Move | 2 | Moves the part along an axis. Y points up. |
| Scale | 3 | Changes the part's `Size` along an axis. |
| Rotate | 4 | Turns the part around an axis. |

The **Snap** group sets the move step (1 unit to start with) and the rotation step (22.5 degrees to start with). Press L to switch the tools between local and global axes. Ctrl+D duplicates the selection, Ctrl+G groups it, and Delete removes it.

A part that Studio adds starts **anchored**: gravity, collisions and forces do not move it. To let physics move a part, turn off `Anchored` in the Properties panel, or click **Anchor** in the **Home** tab (Alt+A). [Part](../../reference/classes/Part/) lists `Anchored` and the other components a part starts with.

## Playtest

Studio runs the place on a local server, so you can test it before you publish it.

1. Click **Play** or press F5. Your character spawns, and you play in the viewport.
2. Walk with W, A, S and D and jump with Space.
3. Click **Stop** or press Shift+F5 to end the test.

The number box next to **Play** sets how many players join the test, from 1 to 8. Each player after the first opens its own window, named Player2, Player3 and so on, so you can see what one player sees of another. **Run** (F8) runs the server simulation in the viewport without a player, and **Test > Pause** pauses and resumes it.

Save the project with **File > Save** (Ctrl+S).

## Next steps

- [Your first script](../scripting/first-script/) attaches a script to a part.
- [Entities](../scripting/instances/) explains the entity tree that scripts change.
- [Publish a place](../publishing/) puts the place online for other players.
- The [API reference](../../reference/) lists every system, class and property that scripts can use.

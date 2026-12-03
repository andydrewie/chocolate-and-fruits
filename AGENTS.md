# Working on Chocolate & Fruits

This repository is the deployable site. Each scene is a self-contained HTML document with its controls, rendering code, and embedded assets. Start with the relevant file.

| Scene | File |
| --- | --- |
| Strawberries (home) | [index.html](index.html) |
| Blueberries | [blueberry/index.html](blueberry/index.html) |
| Pears | [pear/index.html](pear/index.html) |
| Peeled banana | [banana/index.html](banana/index.html) |
| Apple | [apple/index.html](apple/index.html) |

## Find the relevant code

All five HTML files use the same entry points.

| To work on | Find |
| --- | --- |
| Fruit picker and pour buttons | `#fruit-picker`, `#play`, `#more`, `#pause`, `#reset` |
| Orbit, zoom, and touch gestures | `createControls` |
| First pour, extra chocolate, and replay timing | `createPourTimeline` |
| Contact between chocolate, fruit, and plate | `createPourContactSolver` |
| WebGL rendering and fragment shading | `createRenderer`, `#fragment` |
| Software rendering fallback | `createSoftwareRaster` |

To find the contact solver in a scene, run `rg -n -o 'function createPourContactSolver' banana/index.html`. The output gives the line number. For shared UI changes, inspect the corresponding code in all five files.

The README picker uses the five dry opening frames in [media/](media/). Each picture and fruit name share a link to that scene. All five live pages use the [collection cover](share/chocolate-and-fruits.jpg) for messaging and social previews.

## Run and verify

1. Serve the repository root with `python3 -m http.server 8000`. Open `http://localhost:8000/` in a browser.
2. Run `python3 scripts/check.py` to check the page links, titles, and share metadata.
3. For interaction changes, try the opening view, start a pour, select **More chocolate**, and replay. Check a phone-sized viewport for touch controls.

## Publish

GitHub Pages serves the root of the `main` branch. The project URL is `https://andydrewie.github.io/chocolate-and-fruits/`. Keep fruit navigation relative so it works under the repository path. Social previews use absolute URLs because messaging apps fetch the image independently. If the publishing address changes, update the head metadata, README demo link, and the expected URL in `scripts/check.py`.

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

Each page has a `#fruit-picker` navigation element, a `#fragment` shader, and buttons with IDs `play`, `more`, `pause`, and `reset`. Search for a specific ID or function to avoid printing a large embedded image or geometry payload. For UI changes shared by all scenes, inspect the corresponding code in all five files.

The [cover](share/chocolate-and-fruits.jpg) appears in the README and the link preview for every fruit. Keep the collection’s share title and the per-fruit page titles distinct.

## Run and verify

1. Serve the repository root with `python3 -m http.server 8000`. Open `http://localhost:8000/` in a browser.
2. Run `python3 scripts/check.py` to check the page links, titles, and share metadata.
3. For interaction changes, try the opening view, start a pour, select **More chocolate**, and replay. Check a phone-sized viewport for touch controls.

## Publish

GitHub Pages serves the root of the `main` branch. The project URL is `https://andydrewie.github.io/chocolate-and-fruits/`. Keep fruit navigation relative so it works under the repository path. Social previews use absolute URLs because messaging apps fetch the image independently. If the publishing address changes, update the head metadata, README demo link, and the expected URL in `scripts/check.py`.

# Chocolate & Fruits

Pick one of five fruits and pour melted chocolate over it in 3D. Turn the plate to watch the drips from any angle.

**[Try the chocolate pour →](https://andydrewie.github.io/chocolate-and-fruits/)**

[![Melted chocolate pours over strawberries beside blueberries, a pear, a peeled banana, and a red apple on a white plate.](share/chocolate-and-fruits.jpg)](https://andydrewie.github.io/chocolate-and-fruits/)

## Pick your plate

[Strawberries](https://andydrewie.github.io/chocolate-and-fruits/) · [Blueberries](https://andydrewie.github.io/chocolate-and-fruits/blueberry/) · [Pears](https://andydrewie.github.io/chocolate-and-fruits/pear/) · [Banana](https://andydrewie.github.io/chocolate-and-fruits/banana/) · [Apple](https://andydrewie.github.io/chocolate-and-fruits/apple/)

<a href="https://andydrewie.github.io/chocolate-and-fruits/blueberry/"><img src="media/blueberries-pour.jpg" width="352" alt="Open the blueberry scene. Chocolate coats the center berry and drips onto the plate."></a> <a href="https://andydrewie.github.io/chocolate-and-fruits/banana/"><img src="media/banana-coating.jpg" width="352" alt="Open the banana scene. Chocolate coats the curved banana and pools beneath its peeled tips."></a>

Tap **Start pour** for the first drizzle. **More chocolate** adds a second pour that coats the fruit and fills the plate. **Replay pour** lets you start fresh.

- **On a phone** — Swipe sideways to turn the plate. Pull down to zoom in, or pinch with two fingers.
- **With a mouse** — Drag to turn and scroll to zoom.
- **With a keyboard** — Focus the scene, use the arrow keys to rotate, and press `+` or `-` to zoom.

The camera resumes its slow orbit after three idle seconds if motion is enabled and the camera is unpaused.

## Behind the scenes

The five interactive scenes run in your browser. Their fruit geometry, lighting, and chocolate flow are generated in code. The two previews above are frames from the scenes. The cover is a separately generated image.

To run locally, use `python3 -m http.server 8000` from the repository root and open [localhost:8000](http://localhost:8000/).

[Scene files, controls, and verification steps for contributors and agents](AGENTS.md)

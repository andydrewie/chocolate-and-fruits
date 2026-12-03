# Chocolate & Fruits

Choose a fruit to open its plate in 3D.

<table>
  <tr>
    <td colspan="2">
      <a href="https://andydrewie.github.io/chocolate-and-fruits/"><img src="media/strawberries.jpg" alt="Three bright red strawberries with green tops on a white plate." width="100%"><br><strong>Strawberries</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://andydrewie.github.io/chocolate-and-fruits/blueberry/"><img src="media/blueberries.jpg" alt="Three dusty-blue berries with dimpled crowns." width="100%"><br><strong>Blueberries</strong></a>
    </td>
    <td width="50%" valign="top">
      <a href="https://andydrewie.github.io/chocolate-and-fruits/pear/"><img src="media/pears.jpg" alt="Three yellow-green pears, one standing between two resting on their sides." width="100%"><br><strong>Pears</strong></a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://andydrewie.github.io/chocolate-and-fruits/banana/"><img src="media/banana.jpg" alt="A curved ivory banana with gently tapered ends." width="100%"><br><strong>Peeled Banana</strong></a>
    </td>
    <td width="50%" valign="top">
      <a href="https://andydrewie.github.io/chocolate-and-fruits/apple/"><img src="media/apple.jpg" alt="A single red apple with streaked skin and a short stem." width="100%"><br><strong>Apple</strong></a>
    </td>
  </tr>
</table>

Swipe or drag to turn the plate. Pinch or scroll to zoom. The fruit picker at the top of each scene lets you switch plates.

<details>
<summary><strong>How it works and how to run it locally</strong></summary>

Each fruit is a self-contained HTML scene. Its geometry, lighting, and motion are generated in the browser. The five previews above come from the opening frames.

From the repository root, run `python3 -m http.server 8000`, then open [localhost:8000](http://localhost:8000/).

[Scene files, controls, and verification steps](AGENTS.md)

</details>

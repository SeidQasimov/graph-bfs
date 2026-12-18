# Graph Lab — Breadth-First Search (BFS)

An interactive guide to graph representations and the Breadth-First Search (BFS) algorithm, prepared by **Səid Qasımov**.

## Files

* `codding.html` — Main interactive web page (maze lab, graph representations, complexity table, self-check quiz).
* `style.css` — Page layout, theme colors, and responsive styling.
* `bfs.py` — Standalone Python BFS reference implementation using `collections.deque`.

## Features

* Interactive 8×12 maze lab where you can add/remove walls, step through BFS layer by layer, pause/reset, and inspect the live FIFO queue.
* Side-by-side comparison of **adjacency list** and **adjacency matrix** representations.
* Big-O time and space complexity summary.
* 4-question self-check quiz.

## Run Python Example

```bash
python bfs.py
```

Expected output:

```
['A', 'B', 'D']
```

## Live Preview

Open `codding.html` directly in a browser, or enable **GitHub Pages** and visit: `https://<your-username>.github.io/<repo-name>/codding.html`
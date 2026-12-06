# USI Pathfinder — CS 311 Project 2

A terminal-based campus routing program using a weighted, undirected graph,
an adjacency list, and Dijkstra's shortest-path algorithm.

## Requirements

- Python 3.11 or newer
- No third-party packages

## Files

- `pathfinder.py` — graph operations, edge closures, Dijkstra, and route entry point
- `CampusMap.py` — supplied campus waypoints and weighted connections (unchanged)
- `TestPathfinder.py` — supplied behavioral checks (unchanged)
- `RunCampus.py` — supplied schedule simulator and Final Token generator (unchanged)
- `DESIGN.md` — design overview and component diagram
- `Complexity Audit.md` — space and time complexity analysis
- `work_in_progress/` — illustrative implementation checkpoints and development notes

## Run from a terminal

Open a terminal in this folder (the folder containing `pathfinder.py`).

Run the supplied tests:

```bash
python -m unittest -v TestPathfinder.py
```

Run the campus simulator:

```bash
python RunCampus.py
```

When prompted, enter your own USI username. If all checks pass, the simulator
prints a Final Token. Copy that token into Blackboard and take a screenshot
of the same successful terminal run, as required by the project instructions.

On systems where the Python command is `python3`, use `python3` in place of
`python` in both commands.

## What the program does

The graph stores each undirected connection in both endpoint adjacency lists.
Closed connections remain in the base adjacency list but are filtered out by
`neighbors()`. Dijkstra therefore sees only currently open connections.
Reopening an edge makes it available again without rebuilding the graph.

A route result is `(total_travel_time, ordered_path)`. If no route exists,
the result is `None`. A route from a node to itself is `(0, [node])`.

## Clean submission checklist

- [ ] Run the unit tests and confirm they pass.
- [ ] Run the simulator and confirm all schedule checks pass.
- [ ] Enter your own USI username and save the Final Token.
- [ ] Capture a screenshot showing the successful simulator output and token.
- [ ] Save the raw terminal output from that same run if required by your instructor.
- [ ] Commit the final files, push your repository, and create the required `v1.0-final` tag.
- [ ] Submit the repository URL, final commit SHA, tag, token, screenshot, and terminal log in Blackboard.

Do not submit Python virtual environments, `__pycache__` folders, credentials,
or unrelated coursework.

## GitHub setup and final tag

Create your own repository from the instructor's starter template, then connect
this project folder to that repository. From this folder, use the remote URL
for **your own** repository:

```bash
git init
git add .
git commit -m "Complete USI Pathfinder project"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
git tag v1.0-final
git push origin v1.0-final
git rev-parse HEAD
```

If Git is already initialized or `origin` already exists, do not repeat those
setup commands blindly. Check the existing remote with `git remote -v` and
update it only if needed. Record the commit SHA printed by `git rev-parse HEAD`
for Blackboard.

# Task 1 Report Draft: Bidirectional A* vs. A*

## Goal
Compare Bidirectional A* and standard A* on a 2D grid for path optimality, runtime, and nodes expanded.

## Experimental Setup
- Grid size: 30x20
- Walls: random with wall ratio = 0.20
- Heuristic: Manhattan distance
- Trials: 20 start/goal pairs sampled on passable cells
- Implementation: `pathfinding.py`, notebook `Task_1.ipynb`

## Metrics
- Path length (optimality proxy)
- Expanded nodes (search effort)
- Runtime in ms (wall-clock)

## Results Summary
Insert the averages from the notebook run below.

| Metric | A* (avg) | Bidirectional A* (avg) |
| --- | --- | --- |
| Time (ms) | 0.13 | 0.08 |
| Expanded Nodes | 74.75 | 44.65 |
| Path Length | 16.55 | 16.55 |

### Additional Grid Size (50x30, wall ratio 0.20)

| Metric | A* (avg) | Bidirectional A* (avg) |
| --- | --- | --- |
| Time (ms) | 0.25 | 0.23 |
| Expanded Nodes | 143.35 | 125.05 |
| Path Length | 32.00 | 32.00 |

## Observations
- Bidirectional A* reduced runtime and expanded fewer nodes in this setting.
- Path length matched A*, indicating the same optimality on this grid with Manhattan heuristic.

## Figure
Add the bar chart from the notebook (`A* vs. Bidirectional A* (Average over 20 runs)`).

## Discussion
- Bidirectional A* expands from both ends, often reducing the search frontier size.
- Path length should match A* on a grid with consistent heuristic (Manhattan), but confirm with results.
- Differences in runtime can depend on wall density and grid size; mention sensitivity if you vary parameters.

## Limitations
- Single wall ratio and grid size; results may vary for other settings.
- Randomized start/goal selection; repeated runs may change averages.

## Conclusion
Bidirectional A* achieved the same path length as A* while expanding fewer nodes and running faster in this grid setup. The reduction in search effort suggests practical efficiency gains without sacrificing optimality. Results are specific to the tested grid and wall density, so further trials can validate robustness.

# David Log

- Initialized log file. Created `David.md` with a header and baseline entry to track contributions going forward.
- Marked setup task complete in `AGENTs.md` and created log file. Updated the setup checklist to reflect the log file creation.
- Added unidirectional A* implementation plus comparison/visualization cells in `Task_1.ipynb` and moved shared pathfinding code into `pathfinding.py` for reuse. Implemented standard A* for baseline comparison and centralized shared grid/heuristic logic.
- Added unit tests for A* and bidirectional A* in `tests/test_pathfinding.py` and documented test commands in `README.md`. Created basic correctness and no-path tests and described how to run them.
- Drafted comparative analysis write-up template for Task 1 in `task-1.md` with placeholders for metrics and figure. Structured the report section so results can be filled in after experiments.
- Added console table output of average metrics below the comparison plot in `Task_1.ipynb`. Printed a summary of time, expanded nodes, and path length alongside the visualization output.
- Added a matplotlib table visualization of the average metrics in `Task_1.ipynb`. Attempted an in-notebook table figure to complement the bar chart for readability.
- Replaced the matplotlib table with plain text metric lines (time/expanded/path) after the plot in `Task_1.ipynb`. Switched to a simple text format to guarantee visibility across notebook renderers.
- Ran Task 1 experiments (20 trials, 30x20 grid, wall ratio 0.2) and filled `task-1.md` with average metrics and conclusions. Executed the benchmark configuration and recorded averages and summary interpretation.
- Ran an additional Task 1 experiment on a 50x30 grid and recorded averages in `task-1.md`. Added a second grid size to show sensitivity and scale effects.
- Documented notebook usage and parameter tuning steps in `README.md`. Added instructions for running the Task 1 notebook and adjusting grid parameters.
- Added README guidance for adjusting trial count and random seed in `Task_1.ipynb`. Explained where to change randomness and the number of runs to replicate results.
- Exposed grid size, wall ratio, trials, and random seed parameters at the top of the comparison cell in `Task_1.ipynb`. Introduced named variables so experiment settings are easy to tweak.
- Set up Task 2 dataset loading, 80/20 split, scaling, and MLP forward-pass utilities in `Task_2.ipynb`. Loaded Breast Cancer data, applied standardization, and implemented the forward pass for the MLP.
- Documented Task 2 requirements and run steps in `README.md`. Listed required packages and how to execute the notebook for GA training.
- Ran GA training for Task 2 (seed 7, pop 40, gens 60) and recorded train/test accuracy in `Task_2.ipynb`. Executed the GA loop and captured the reported metrics in the notebook.
- Drafted Task 2 report write-up template with configuration and results in `task-2.md`. Summarized setup, parameters, and outcomes for inclusion in the final report.

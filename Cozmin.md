# Cozmin Log

- Initialized log file. Created `Cozmin.md` with a header and an initial entry so future work can be tracked in one place.
- Marked setup task complete in `AGENTs.md` and created log file. Updated the checklist to reflect that the log file exists and is ready for use.
- Implemented Bidirectional A* core logic and grid utilities in `Task_1.ipynb`. Added the grid data structure, Manhattan heuristic, and the alternating forward/backward expansion routine used by the bidirectional search.
- Implemented GA operators (selection, crossover, mutation), fitness evaluation, and training loop for MLP weights in `Task_2.ipynb`. Built the genetic algorithm flow that evolves the weight vector over generations using tournament selection, single-point crossover, and Gaussian mutation.
- Added bidirectional path reconstruction and meeting-point stopping logic to the Task 1 implementation in `Task_1.ipynb`. Ensured the search stops when frontiers meet and correctly stitches the forward and backward paths into a single route.
- Defined GA hyperparameters and population initialization in `Task_2.ipynb`. Set population size, mutation/crossover rates, and created uniform random initialization for the weight vectors.

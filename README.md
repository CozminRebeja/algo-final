# Algorithms Assignment

## Task 1 (Bidirectional A*)

Core pathfinding logic lives in `pathfinding.py` and is demonstrated in `Task_1.ipynb`.

### Using `Task_1.ipynb`

1. Open the notebook in Jupyter or VS Code.
2. Ensure your kernel has `matplotlib` installed:
   - `/opt/homebrew/bin/python3 -m pip install matplotlib --user`
3. Run all cells from top to bottom.
4. The comparison cell prints average metrics and shows a bar chart.

### Changing Grid Size or Wall Ratio

In the comparison cell, edit the `build_grid(...)` call:

```python
grid = build_grid(width=30, height=20, wall_ratio=0.2)
```

Try different sizes or densities, then re-run the comparison cell to update the plot and metrics.

### Changing Number of Trials or Random Seed

In the comparison cell, update the seed and trial loop:

```python
random.seed(7)

for _ in range(20):
    ...
```

Change the seed value for different random grids and increase/decrease the trial count for more or fewer runs.

## Tests

Run the unit tests with Python's built-in unittest runner:

```bash
python3 -m unittest discover -s tests
```

If you only want Task 1 tests:

```bash
python3 -m unittest tests.test_pathfinding
```

## Task 2 (GA for ANN)

The GA-trained MLP is implemented in `Task_2.ipynb`.

### Requirements

- `numpy`
- `scikit-learn`

Install (example):

```bash
python3 -m pip install numpy scikit-learn
```

### Running the Notebook

1. Open `Task_2.ipynb`.
2. Run cells top-to-bottom to train the GA and print train/test accuracy and generation count.

import unittest

from pathfinding import AStar, BidirectionalAStar, Grid


class PathfindingTests(unittest.TestCase):
    def test_astar_finds_path(self):
        grid = Grid(width=5, height=5, walls={(2, 2), (2, 3)})
        solver = AStar(grid)
        result = solver.search((0, 0), (4, 4))
        self.assertTrue(result.path)
        self.assertEqual(result.path[0], (0, 0))
        self.assertEqual(result.path[-1], (4, 4))

    def test_bidirectional_matches_astar_length(self):
        grid = Grid(width=6, height=6, walls={(3, 2), (3, 3), (3, 4)})
        start, goal = (0, 0), (5, 5)
        a_res = AStar(grid).search(start, goal)
        b_res = BidirectionalAStar(grid).search(start, goal)
        self.assertTrue(a_res.path)
        self.assertTrue(b_res.path)
        self.assertEqual(len(a_res.path), len(b_res.path))

    def test_no_path_returns_empty(self):
        walls = {(1, 0), (1, 1), (1, 2)}
        grid = Grid(width=3, height=3, walls=walls)
        start, goal = (0, 1), (2, 1)
        a_res = AStar(grid).search(start, goal)
        b_res = BidirectionalAStar(grid).search(start, goal)
        self.assertEqual(a_res.path, [])
        self.assertEqual(b_res.path, [])


if __name__ == "__main__":
    unittest.main()

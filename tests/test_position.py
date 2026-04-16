import unittest
from unittest.mock import MagicMock

from src import Position, Orientation


class TestPosition(unittest.TestCase):
    def testPositionDistance(self):
        position = Position(0, 0)
        position2 = Position(0, 1)
        distance = position.point_distance(position2)
        self.assertEqual(distance, 1)
        distance2 = position2.point_distance(position)
        self.assertEqual(distance2, 1)

    def testMove(self):
        position = Position(0, 0)
        position.move_north = MagicMock()
        position.move(1, Orientation.North)
        position.move_north.assert_called_once_with(1)

    def testMoveCardinal(self):
        position = Position(0, 0)
        position2 = position.move_north(1)
        self.assertEqual(position2, Position(0, 1))

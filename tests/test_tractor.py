import unittest
from unittest.mock import patch

from src import Tractor, Orientation, Position, Rotation

class TestTractor(unittest.TestCase):

    def testTractorCreation(self):
        tractor = Tractor()
        self.assertEqual(tractor.orientation, Orientation.North)
        self.assertEqual(tractor.position, Position(0, 0))

    def testTractorRotation(self):
        tractor = Tractor()
        tractor.rotate_tractor(Rotation.CLOCK_WISE)
        self.assertEqual(tractor.orientation, Orientation.East)
        tractor.rotate_tractor(Rotation.COUNTER_CLOCK_WISE)
        self.assertEqual(tractor.orientation, Orientation.North)
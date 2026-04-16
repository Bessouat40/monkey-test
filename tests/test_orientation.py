import unittest

from src import Orientation


class TestOrientation(unittest.TestCase):
    def testOrientationRotation(self):
        orientation = Orientation.East
        orientation2 = orientation.rotate_clock_wise()
        self.assertEqual(orientation2, Orientation.South)
        orientation3 = orientation2.rotate_counter_clock_wise()
        self.assertEqual(orientation3, Orientation.East)

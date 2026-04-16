from enum import Enum
from typing import Self
from dataclasses import dataclass

class Orientation(Enum):
    North = "N"
    South = "S"
    East = "E"
    West = "O"

    def rotate_clock_wise(self) -> Self:
        """
        Apply a 90° clock wise rotation to the current orientation.

        Returns:
            Self: Return the orientation resulting of the 90° clock wise rotation
        """
        match self:
            case Orientation.North:
                return Orientation.East
            case Orientation.East:
                return Orientation.South
            case Orientation.South:
                return Orientation.West
            case Orientation.West:
                return Orientation.North

    def rotate_counter_clock_wise(self):
        """
        Apply a 90° counter clock wise rotation to the current orientation.

        Returns:
            Self: Return the orientation resulting of the 90° counter clock wise rotation
        """
        match self:
            case Orientation.North:
                return Orientation.West
            case Orientation.West:
                return Orientation.South
            case Orientation.South:
                return Orientation.East
            case Orientation.East:
                return Orientation.North

@dataclass
class Position:
    x: int
    y: int

    def move_north(self, n: int) -> Self:
        return Position(self.x, self.y + n)
    
    def move_south(self, n:int) -> Self:
        return Position(self.x, self.y - n)
    
    def move_west(self, n:int) -> Self:
        return Position(self.x - n, self.y)
    
    def move_east(self, n: int) -> Self:
        return Position(self.x + n, self.y)
    
    def move(self, n: int, orientation: Orientation) -> Self:
        match orientation:
            case Orientation.North:
                return self.move_north(n)
            case Orientation.East:
                return self.move_east(n)
            case Orientation.West:
                return self.move_west(n)
            case Orientation.South:
                return self.move_south(n)
            
    def point_distance(self, position: Self) -> int:
        return abs(self.x - position.x) + abs(self.y - position.y)

class Rotation(Enum):
    CLOCK_WISE = "clock_wise"
    COUNTER_CLOCK_WISE = "counter_clock_wise"

class Instruction(Enum):
    D = "D"
    G = "G"
    A = "A"
    S = "S"

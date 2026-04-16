from .models import Position, Orientation, Rotation


class Tractor:
    """
    Tractor used to harvest bananas.
    """

    def __init__(self):
        self.position = Position(0, 0)
        self.orientation = Orientation.North

    def update_position(self, new_position: Position) -> None:
        self.position = new_position

    def update_orientation(self, orientation: Orientation) -> None:
        self.orientation = orientation

    def rotate_tractor(self, rotation: Rotation) -> None:
        match rotation:
            case Rotation.CLOCK_WISE:
                self.update_orientation(self.orientation.rotate_clock_wise())
            case Rotation.COUNTER_CLOCK_WISE:
                self.update_orientation(self.orientation.rotate_counter_clock_wise())

    def estimate_new_position(self, n: int) -> Position:
        return self.position.move(n, self.orientation)

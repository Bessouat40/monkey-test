from .models import Position


class Field:
    """
    A field is a place where we cultivate bananas.
    """

    def __init__(self, width: int, height: int = None) -> None:
        """
        Args:
            width (int): Width of the field
            height (int, optional): Height of the field, if not provided, a square field is created.
        """
        self.width = width
        self.height = height or width

    def check_position(self, position: Position) -> bool:
        """
        Check if a given position is inside the field.

        Args:
            position (Position): Position we want to check.

        Raises:
            ValueError: We accept only positive values for x or y values.
            ValueError: We raise an error if value is outside the field.

        Returns:
            bool: Return True if the position is in the field.
        """
        if position.x < 0 or position.y < 0:
            raise ValueError(
                "At least one of x or y coordinate is negative and it's not possible."
            )

        if position.x >= self.width or position.y >= self.height:
            raise ValueError(
                f"The position : ({position.x}, {position.y}) is out of the field"
            )

        return True

import asyncio
import logging

from .field import Field
from .tractor import Tractor
from .models import Instruction, Position, Rotation

logger = logging.getLogger(__name__)


class FarmManager:
    """
    FarmManager is the class that manage interactions on the field : it handle instruction and execute it modifying tractor behavior.
    """

    def __init__(self, field: Field, tractor: Tractor) -> None:
        """
        Args:
            field (Field): Field we want to cultivate bananas on
            tractor (Tractor): Tractor we want to use to harvest bananas
        """
        self.field = field
        self.tractor = tractor

    async def execute_instruction(self, instruction: Instruction, **kwargs) -> int:
        """
        Function that handle instruction and execute it.

        Args:
            instruction (Instruction): Instruction we want to execute

        Raises:
            KeyError: if parameters are missing to execute instruction

        Returns:
            int: _description_
        """
        execution_time = 0
        match instruction:
            case Instruction.D:
                self.tractor.rotate_tractor(Rotation.CLOCK_WISE)
                execution_time = 100
            case Instruction.G:
                self.tractor.rotate_tractor(Rotation.COUNTER_CLOCK_WISE)
                execution_time = 100
            case Instruction.A:
                n = kwargs.get("n", None)
                if n is None:
                    raise KeyError("n value if missing for tractor to move")
                new_position = self.tractor.estimate_new_position(n)
                self.field.check_position(new_position)
                self.tractor.update_position(new_position)
                execution_time = 500 * n
            case Instruction.S:
                orientation = kwargs.get("orientation", None)
                x = kwargs.get("x", None)
                y = kwargs.get("y", None)
                if x is None or y is None:
                    raise KeyError(
                        "Some x or y value is missing for tractor position update"
                    )
                if orientation is None:
                    raise KeyError("Orientation is missing for tractor position update")
                new_position = Position(x, y)
                self.tractor.update_orientation(orientation)
                self.field.check_position(new_position)
                self.tractor.update_position(new_position)
        await asyncio.sleep(execution_time / 1000)
        logger.info(
            f"Tractor position: ({self.tractor.position.x}, {self.tractor.position.y}, {self.tractor.orientation.value})"
        )

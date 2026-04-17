from contextlib import asynccontextmanager
import logging

from fastapi import FastAPI, HTTPException, Request
import re
import asyncio

from src import FarmManager, Field, Instruction, Tractor, Orientation

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)
logger = logging.getLogger(__name__)

field = Field(100)
tractor = Tractor()
farmManager = FarmManager(field, tractor)

queue = asyncio.Queue()


async def tractor_worker():
    while True:
        instruction, kwargs = await queue.get()
        try:
            await farmManager.execute_instruction(instruction, **kwargs)
        except Exception as e:
            logger.error(f"Error occurred: {e}", exc_info=True)
        finally:
            queue.task_done()


@asynccontextmanager
async def lifespan(app: FastAPI):
    task = asyncio.create_task(tractor_worker())
    yield
    task.cancel()


app = FastAPI(lifespan=lifespan)


def extract_instruction(instruction_string: str) -> tuple[Instruction, dict]:
    instruction_string = instruction_string.strip().upper()
    if not instruction_string:
        raise ValueError("Instruction is empty")

    try:
        instruction = Instruction(instruction_string[0])
    except ValueError:
        raise ValueError(f"Unknown instruction : {instruction_string[0]}")

    kwargs = {}
    match = re.search(r"\(([^)]+)\)", instruction_string)

    if match:
        raw_params = [p.strip() for p in match.group(1).split(",")]

        if instruction == Instruction.A:
            kwargs["n"] = int(raw_params[0])

        elif instruction == Instruction.S:
            kwargs["x"] = int(raw_params[0])
            kwargs["y"] = int(raw_params[1])
            kwargs["orientation"] = Orientation(raw_params[2])

    return instruction, kwargs


@app.post("/")
async def execute_instruction(request: Request):
    raw_body = await request.body()

    instruction_string = raw_body.decode("utf-8").strip()
    if not instruction_string:
        return {"message": "Aucune instruction reçue"}

    try:
        instruction, kwargs = extract_instruction(instruction_string)
        logger.debug(f"Received instruction: {instruction}, kwargs: {kwargs}")
        await queue.put((instruction, kwargs))

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    return {"message": f"Instruction : {instruction.value} is waiting for execution..."}

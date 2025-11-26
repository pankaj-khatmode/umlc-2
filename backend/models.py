from pydantic import BaseModel
from typing import Optional

class ExecutionRequest(BaseModel):
    language: str
    code: str
    input_data: Optional[str] = ""

class ExecutionResult(BaseModel):
    stdout: str
    stderr: str
    exit_code: int
    execution_time: float
    error: Optional[str] = None

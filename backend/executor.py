import subprocess
import os
import tempfile
import shutil
import uuid
import time
from typing import Optional
from models import ExecutionResult
from strategies import get_strategy

def format_output(stdout: str, input_data: str) -> str:
    """Format output to show input values next to prompts."""
    if not input_data.strip():
        return stdout

    input_lines = input_data.splitlines()
    if not input_lines:
        return stdout
    
    # Common prompt patterns
    prompt_patterns = [
        "Enter first number:",
        "Enter second number:",
        "Enter a number:",
        "Enter number:",
        "Input:",
        "enter",
    ]
    
    result = stdout
    input_index = 0
    
    # Try to insert input values after prompts
    for pattern in prompt_patterns:
        if pattern.lower() in stdout.lower() and input_index < len(input_lines):
            # Find the position of the pattern (case-insensitive)
            import re
            matches = list(re.finditer(re.escape(pattern), result, re.IGNORECASE))
            
            for match in matches:
                if input_index < len(input_lines):
                    # Insert the input value with a newline right after the prompt
                    pos = match.end()
                    result = result[:pos] + " " + input_lines[input_index] + "\n" + result[pos:]
                    input_index += 1
    
    return result

class ExecutionService:
    def __init__(self, timeout: int = 5):
        self.timeout = timeout

    def execute(self, language: str, code: str, input_data: str = "") -> ExecutionResult:
        strategy = get_strategy(language)
        if not strategy:
            return ExecutionResult(
                stdout="",
                stderr="Unsupported language",
                exit_code=1,
                execution_time=0,
                error="Unsupported language"
            )

        # Create a temporary directory for execution
        temp_dir = tempfile.mkdtemp()
        try:
            # Create source file
            file_name = strategy.get_filename(code)
            file_path = os.path.join(temp_dir, file_name)
            
            with open(file_path, "w") as f:
                f.write(code)

            start_time = time.time()

            # Compile
            success, stdout, stderr = strategy.compile(file_path)
            if not success:
                return ExecutionResult(
                    stdout=stdout,
                    stderr=stderr,
                    exit_code=1,
                    execution_time=time.time() - start_time,
                    error="Compilation Failed"
                )

            # Run
            run_command = strategy.get_run_command(file_path)
            
            try:
                process = subprocess.run(
                    run_command,
                    input=input_data,
                    capture_output=True,
                    text=True,
                    timeout=self.timeout,
                    cwd=temp_dir
                )
                
                # Format output to show input values
                formatted_stdout = format_output(process.stdout, input_data)
                
                return ExecutionResult(
                    stdout=formatted_stdout,
                    stderr=process.stderr,
                    exit_code=process.returncode,
                    execution_time=time.time() - start_time
                )

            except subprocess.TimeoutExpired:
                return ExecutionResult(
                    stdout="",
                    stderr="Execution timed out",
                    exit_code=124,
                    execution_time=self.timeout,
                    error="Timeout"
                )
            except Exception as e:
                return ExecutionResult(
                    stdout="",
                    stderr=str(e),
                    exit_code=1,
                    execution_time=time.time() - start_time,
                    error="Execution Error"
                )

        finally:
            # Cleanup
            shutil.rmtree(temp_dir, ignore_errors=True)

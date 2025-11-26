import abc
import os
import subprocess
import tempfile
import uuid
from typing import Tuple, List

class LanguageStrategy(abc.ABC):
    @abc.abstractmethod
    def get_extension(self) -> str:
        pass

    @abc.abstractmethod
    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        """
        Compiles the code if necessary.
        Returns: (success, stdout, stderr)
        """
        return True, "", ""

    @abc.abstractmethod
    def get_run_command(self, file_path: str) -> List[str]:
        pass

    def get_filename(self, code: str) -> str:
        return f"Main{self.get_extension()}"

class PythonStrategy(LanguageStrategy):
    def get_extension(self) -> str:
        return ".py"

    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        return True, "", ""

    def get_run_command(self, file_path: str) -> List[str]:
        return ["python", file_path]

class JavaStrategy(LanguageStrategy):
    def get_extension(self) -> str:
        return ".java"

    def get_filename(self, code: str) -> str:
        import re
        match = re.search(r'public\s+class\s+(\w+)', code)
        if match:
            return f"{match.group(1)}.java"
        return "Main.java"

    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        # Java requires the class name to match the file name.
        # We assume the user provides a class named 'Main' or we handle it.
        # For simplicity, we might rename the file to Main.java if the code contains 'class Main'
        # Or we just compile and run the class file generated.
        
        compile_cmd = ["javac", file_path]
        try:
            result = subprocess.run(compile_cmd, capture_output=True, text=True, check=False)
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)

    def get_run_command(self, file_path: str) -> List[str]:
        # file_path is .../Main.java
        # classpath is the directory of file_path
        directory = os.path.dirname(file_path)
        filename = os.path.basename(file_path)
        class_name = os.path.splitext(filename)[0]
        return ["java", "-cp", directory, class_name]

class NodeStrategy(LanguageStrategy):
    def get_extension(self) -> str:
        return ".js"

    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        return True, "", ""

    def get_run_command(self, file_path: str) -> List[str]:
        return ["node", file_path]

class CStrategy(LanguageStrategy):
    def get_extension(self) -> str:
        return ".c"

    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        output_binary = os.path.splitext(file_path)[0] + ".exe"
        compile_cmd = ["gcc", file_path, "-o", output_binary]
        try:
            result = subprocess.run(compile_cmd, capture_output=True, text=True, check=False)
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)

    def get_run_command(self, file_path: str) -> List[str]:
        output_binary = os.path.splitext(file_path)[0] + ".exe"
        return [output_binary]

class CppStrategy(LanguageStrategy):
    def get_extension(self) -> str:
        return ".cpp"

    def compile(self, file_path: str) -> Tuple[bool, str, str]:
        output_binary = os.path.splitext(file_path)[0] + ".exe"
        compile_cmd = ["g++", file_path, "-o", output_binary]
        try:
            result = subprocess.run(compile_cmd, capture_output=True, text=True, check=False)
            return result.returncode == 0, result.stdout, result.stderr
        except Exception as e:
            return False, "", str(e)

    def get_run_command(self, file_path: str) -> List[str]:
        output_binary = os.path.splitext(file_path)[0] + ".exe"
        return [output_binary]

def get_strategy(language: str) -> LanguageStrategy:
    strategies = {
        "python": PythonStrategy(),
        "java": JavaStrategy(),
        "javascript": NodeStrategy(),
        "c": CStrategy(),
        "cpp": CppStrategy(),
        "c++": CppStrategy()
    }
    return strategies.get(language.lower())

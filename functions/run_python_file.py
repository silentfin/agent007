import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a python file with given arguments if any",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Python file path that needs to be run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Arguments for the python file",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )
        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_file_path]
        if args:
            command.extend(args)
        run_command = subprocess.run(
            command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30
        )
        output_string = ""
        if run_command.returncode != 0:
            output_string += f"Process exited with code {run_command.returncode}\n"
        if run_command.stderr is None and run_command.stdout is None:
            output_string += "No output produced\n"
        else:
            output_string += f"STDOUT: {run_command.stdout}\n"
            output_string += f"STDERR: {run_command.stderr}\n"
        return output_string
    except Exception as e:
        return f"Error: executing Python file: {e}"

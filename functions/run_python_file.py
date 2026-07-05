#!/usr/bin/env python3

import os
import subprocess

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run Python script from file path relative to the working directory.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to run Python script from, relative to the working directory (default is the working directory itself).",
                },
                "args": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "Arguments for the Python script to run with.",
                },
            },
        },
    },
}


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
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        cmd = ["python3", target_file_path]
        if args:
            cmd.extend(args)
        completed_process = subprocess.run(
            cmd, cwd=working_dir_abs, capture_output=True, text=True, timeout=30
        )

        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"
        if not completed_process.stdout and not completed_process.stderr:
            return "No output produced"
        else:
            return f"- STDOUT: {completed_process.stdout}\n- STDERR: {completed_process.stderr}\n"
    except Exception as e:
        return f'Error: executing Python file: "{e}"'


if __name__ == "__main__":
    print(run_python_file("calculator/", "test.py"))

#!/usr/bin/env python3

import os

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write content to file path relative to the working directory.",
        "parameters": {
            "type": "object",
            "required": ["file_path", "str"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to write content to, relative to the working directory (default is the working directory itself).",
                },
                "content": {
                    "type": "string",
                    "description": "Content to be written to file_path.",
                },
            },
        },
    },
}


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        working_dir_abs: str = os.path.abspath(working_directory)
        target_file_path: str = os.path.normpath(
            os.path.join(working_dir_abs, file_path)
        )
        valid_target_file_path: str = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # parent_dir = target_file_path.split("/")[:-1]
        parent_dir = os.path.dirname(file_path)
        if parent_dir:
            os.makedirs("/".join(parent_dir), exist_ok=True)

        with open(target_file_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f'Error: Cannot write file content: "{e}"'

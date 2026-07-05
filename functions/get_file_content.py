#!/usr/bin/env python3

import os

from config import MAX_CHARS

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Read file content from file path relative to the working directory. Read limit is 10000 chars; rest of content is truncated.",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "File path to read file content from, relative to the working directory (default is the working directory itself).",
                },
            },
        },
    },
}


def get_file_content(working_directory: str, file_path: str = ".") -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = (
            os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs
        )

        if not valid_target_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        content: str
        with open(target_file_path, "r") as f:
            content = f.read(MAX_CHARS)

            residual = f.read()
            if residual:
                content += (
                    f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )

        return content
    except Exception as e:
        return f'Error: Cannot read file content: "{e}"'

#!/usr/bin/env python3

import os

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}


def get_files_info(working_directory: str, directory: str = ".", level: int = 0) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = (
            os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        )

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        files_info = []
        with os.scandir(target_dir) as dir:
            for f in dir:
                stat = f.stat()
                info = f"{'\t' * level}├── {f.name}: file_size={stat.st_size} bytes, is_dir={f.is_dir()}"
                files_info.append(info)
                if f.is_dir() and not f.name.startswith((".", "_")):
                    files_info.append(get_files_info(target_dir, f.name, level + 1))

        return "\n".join(files_info)
    except Exception as e:
        return f'Error: Cannot get files info: "{e}"'

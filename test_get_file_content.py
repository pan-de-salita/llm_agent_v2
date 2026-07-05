#!/usr/bin/env python3

from functions.get_file_content import get_file_content

result = get_file_content("", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

working_dir = "calculator"
file_paths = [
    "main.py",
    "pkg/calculator.py",
    "/bin/cat",
    "pkg/does_not_exist.py",
]

for fp in file_paths:
    print(get_file_content(working_dir, fp))

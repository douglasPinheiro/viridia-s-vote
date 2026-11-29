"""Helpers to load pure-Python code from Ren'Py .rpy files without editing game files."""
from pathlib import Path
import textwrap


def load_init_python(source_file: Path, namespace=None):
    """Extract and execute the first `init python:` block from an .rpy file.

    Intended for files whose init-python block contains ordinary Python classes/functions
    and does not require Ren'Py runtime APIs.
    """
    source = source_file.read_text(encoding="utf-8")
    lines = source.splitlines()
    start = None
    for index, line in enumerate(lines):
        if line.strip() == "init python:":
            start = index + 1
            break
    if start is None:
        raise ValueError(f"No 'init python:' block found in {source_file}")

    block = []
    for line in lines[start:]:
        # A top-level non-empty line means the block ended.
        if line.strip() and not line.startswith("    "):
            break
        block.append(line[4:] if line.startswith("    ") else line)

    code = textwrap.dedent("\n".join(block))
    namespace = namespace if namespace is not None else {}
    exec(compile(code, str(source_file), "exec"), namespace)
    return namespace

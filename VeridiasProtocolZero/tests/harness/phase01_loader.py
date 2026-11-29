import re
import textwrap
from pathlib import Path

def find_phase01_source(project_root=None):
    root = Path(project_root or Path.cwd())
    for path in root.glob("game/**/*.rpy"):
        try:
            source = path.read_text(encoding="utf-8")
        except Exception:
            continue
        if all(f"def {name}" in source for name in (
            "phase01_bubble_sort", "phase01_merge_sort", "phase01_quick_sort")):
            return path, source
    raise FileNotFoundError("Não encontrei o código dos três algoritmos da Fase 01 em game/.")

def extract_init_python(source):
    match = re.search(r"(?m)^init python:\s*$", source)
    if not match:
        raise ValueError("Bloco init python não encontrado.")
    block = []
    for line in source[match.end():].splitlines():
        if line.strip() and not line.startswith((" ", "\t")):
            break
        block.append(line)
    return textwrap.dedent("\n".join(block))

def load_phase01(project_root=None):
    path, source = find_phase01_source(project_root)
    namespace = {}
    code = extract_init_python(source)
    exec(compile(code, str(path), "exec"), namespace)
    return namespace, path

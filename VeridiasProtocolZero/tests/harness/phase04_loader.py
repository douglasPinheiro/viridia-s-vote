from pathlib import Path
import re
import textwrap

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "game"

class Store:
    pass

class RenpyMock:
    @staticmethod
    def restart_interaction():
        pass


def load_phase04():
    files = list(GAME.rglob("*.rpy"))
    structure_file = next((p for p in files if "class Phase04AVLTree" in p.read_text(encoding="utf-8", errors="ignore")), None)
    logic_file = next((p for p in files if "def phase04_insert_choice" in p.read_text(encoding="utf-8", errors="ignore")), None)
    if structure_file is None or logic_file is None:
        raise FileNotFoundError("Não foi possível localizar os arquivos .rpy da Fase 04 (estrutura AVL e lógica).")

    ns = {"store": Store(), "renpy": RenpyMock()}
    def extract_init_python(source):
        chunks = []
        lines = source.splitlines()
        i = 0
        while i < len(lines):
            if lines[i].strip() == "init python:":
                i += 1
                block = []
                while i < len(lines) and (not lines[i].strip() or lines[i].startswith("    ")):
                    block.append(lines[i][4:] if lines[i].startswith("    ") else lines[i])
                    i += 1
                chunks.append(textwrap.dedent("\n".join(block)))
            else:
                i += 1
        return chunks
    for path in (structure_file, logic_file):
        source = path.read_text(encoding="utf-8", errors="ignore")
        for chunk in extract_init_python(source):
            exec(chunk, ns)
    data_file = next((p for p in files if "default phase04_states" in p.read_text(encoding="utf-8", errors="ignore")), None)
    if data_file:
        source = data_file.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r"default phase04_states\s*=\s*(\[[^\n]+\])", source)
        ns["store"].phase04_states = eval(m.group(1)) if m else [30,20,10,40,50,60,70]
    else:
        ns["store"].phase04_states = [30,20,10,40,50,60,70]
    ns["store"].phase04_total_states = len(ns["store"].phase04_states)
    return ns

NS = load_phase04()

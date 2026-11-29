"""Load Phase 03 Ren'Py init-python code externally for tests; never writes to game/."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
GAME = ROOT / "game"
NS = {}


def _extract_init_python_blocks(source: str):
    lines = source.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        if re.match(r"^\s*init\s+python\s*:\s*$", lines[i]):
            start = i + 1
            i = start
            body = []
            while i < len(lines):
                line = lines[i]
                if line.strip() and not line.startswith("    "):
                    break
                body.append(line[4:] if line.startswith("    ") else line)
                i += 1
            blocks.append("\n".join(body))
        else:
            i += 1
    return blocks


def load_phase03():
    if not GAME.exists():
        raise FileNotFoundError(f"Ren'Py game directory not found: {GAME}")

    candidates = []
    for file in GAME.rglob("*.rpy"):
        try:
            text = file.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for block in _extract_init_python_blocks(text):
            if any(token in block for token in (
                "PHASE03_NODES", "PHASE03_EDGES", "PHASE03_ADJACENCY",
                "Phase03Queue", "Phase03Stack", "phase03_initialize",
            )):
                candidates.append((file, block))

    # Execute relevant blocks with Ren'Py-independent globals. Blocks that are
    # unrelated or depend on unavailable UI/Ren'Py APIs are skipped if they fail.
    errors = []
    for file, block in candidates:
        try:
            exec(compile(block, str(file), "exec"), NS)
        except Exception as exc:
            errors.append(f"{file}: {type(exc).__name__}: {exc}")

    required = [
        "phase03_initialize", "phase03_ui_choose_bfs_node",
        "phase03_initialize_dfs", "phase03_dfs_choose_neighbor",
        "phase03_dfs_available_neighbors", "phase03_dfs_auto_backtrack",
        "phase03_is_completed", "PHASE03_NODES", "PHASE03_ADJACENCY",
    ]
    missing = [name for name in required if name not in NS]
    if missing:
        raise RuntimeError(
            "Could not load Phase 03 code symbols: " + ", ".join(missing)
            + "\nRelevant source blocks found: " + str(len(candidates))
            + "\nLoad errors: " + " | ".join(errors)
        )
    return NS


NS = load_phase03()

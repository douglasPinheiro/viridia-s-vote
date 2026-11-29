default phase03_seal_recovered = False

init python:

    PHASE03_NODES = {
        "A": {"name": "Entrada",        "x": 0.10, "y": 0.50},
        "B": {"name": "Distribuição",   "x": 0.30, "y": 0.25},
        "C": {"name": "Indexação",      "x": 0.30, "y": 0.75},
        "D": {"name": "Autenticação",   "x": 0.50, "y": 0.50},
        "H": {"name": "Relay",          "x": 0.65, "y": 0.25},
        "E": {"name": "Arquivo",        "x": 0.65, "y": 0.75},
        "G": {"name": "Controle",       "x": 0.80, "y": 0.50},
        "F": {"name": "Destino",        "x": 0.95, "y": 0.50},
    }

    PHASE03_EDGES = [
        ("A", "B"),
        ("A", "C"),
        ("B", "D"),
        ("B", "H"),
        ("C", "D"),
        ("C", "E"),
        ("D", "G"),
        ("E", "H"),
        ("H", "G"),
        ("G", "F"),
    ]

    PHASE03_ADJACENCY = {
        "A": ["B", "C"],
        "B": ["A", "D", "H"],
        "C": ["A", "D", "E"],
        "D": ["B", "C", "G"],
        "E": ["C", "H"],
        "F": ["G"],
        "G": ["D", "F", "H"],
        "H": ["B", "E", "G"],
    }
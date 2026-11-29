import pytest
from tests.harness.phase03_loader import NS


def fresh():
    NS["phase03_initialize"]()


def test_initialize_starts_bfs_at_a():
    fresh()
    q = NS["phase03_bfs_queue"]
    assert q.peek() == "A"
    assert NS["phase03_bfs_discovered"] == ["A"]
    assert NS["phase03_bfs_visited"] == []
    assert NS["phase03_current_algorithm"] == "BFS"


def test_expected_node_is_queue_front():
    fresh()
    assert NS["phase03_bfs_expected_next"]() == "A"
    NS["phase03_ui_choose_bfs_node"]("A")
    assert NS["phase03_bfs_expected_next"]() == NS["phase03_bfs_queue"].peek()


def test_wrong_bfs_choice_does_not_mutate_queue_or_visited():
    fresh()
    before_queue = NS["phase03_bfs_queue"].to_list()
    before_visited = list(NS["phase03_bfs_visited"])
    NS["phase03_ui_choose_bfs_node"]("B")
    assert NS["phase03_bfs_queue"].to_list() == before_queue
    assert NS["phase03_bfs_visited"] == before_visited
    assert "ERRO" in NS["phase03_feedback"]


def test_bfs_processes_all_nodes_and_completes():
    fresh()
    while not NS["phase03_bfs_completed"]:
        node = NS["phase03_bfs_expected_next"]()
        assert node is not None
        NS["phase03_ui_choose_bfs_node"](node)
    assert len(NS["phase03_bfs_visited"]) == len(NS["PHASE03_NODES"])
    assert set(NS["phase03_bfs_visited"]) == set(NS["PHASE03_NODES"])
    assert NS["phase03_bfs_queue"].is_empty()


def test_bfs_path_is_valid_and_shortest_distance_matches_bfs():
    fresh()
    while not NS["phase03_bfs_completed"]:
        NS["phase03_ui_choose_bfs_node"](NS["phase03_bfs_expected_next"]())
    path = NS["phase03_bfs_path"]
    adjacency = NS["PHASE03_ADJACENCY"]
    assert path[0] == "A"
    assert path[-1] == "F"
    for a, b in zip(path, path[1:]):
        assert b in adjacency[a]

    # Independently compute shortest distance for comparison.
    from collections import deque
    distances = {"A": 0}
    queue = deque(["A"])
    while queue:
        node = queue.popleft()
        for neighbor in adjacency[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                queue.append(neighbor)
    assert len(path) - 1 == distances["F"]


def test_bfs_rejects_selection_after_completion():
    fresh()
    while not NS["phase03_bfs_completed"]:
        NS["phase03_ui_choose_bfs_node"](NS["phase03_bfs_expected_next"]())
    NS["phase03_ui_choose_bfs_node"]("A")
    assert "conclu" in NS["phase03_feedback"].lower()

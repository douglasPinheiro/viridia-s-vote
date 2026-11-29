from tests.harness.phase03_loader import NS


def finish_bfs():
    NS["phase03_initialize"]()
    while not NS["phase03_bfs_completed"]:
        NS["phase03_ui_choose_bfs_node"](NS["phase03_bfs_expected_next"]())


def test_dfs_cannot_start_before_bfs_completion():
    NS["phase03_initialize"]()
    assert NS["phase03_initialize_dfs"]() is False
    assert NS["phase03_current_algorithm"] == "BFS"
    assert not NS["phase03_dfs_started"]


def test_dfs_initializes_stack_with_a():
    finish_bfs()
    assert NS["phase03_initialize_dfs"]() is True
    stack = NS["phase03_dfs_stack"]
    assert stack.peek() == "A"
    assert NS["phase03_dfs_visited"] == ["A"]
    assert NS["phase03_current_algorithm"] == "DFS"


def test_dfs_available_neighbors_are_connected_and_unvisited():
    finish_bfs()
    NS["phase03_initialize_dfs"]()
    current = NS["phase03_dfs_stack"].peek()
    available = NS["phase03_dfs_available_neighbors"]()
    assert set(available) <= set(NS["PHASE03_ADJACENCY"][current])
    assert not (set(available) & set(NS["phase03_dfs_visited"]))


def test_dfs_rejects_non_neighbor_without_mutating_state():
    finish_bfs()
    NS["phase03_initialize_dfs"]()
    before_stack = NS["phase03_dfs_stack"].to_list()
    before_visited = list(NS["phase03_dfs_visited"])
    current = NS["phase03_dfs_stack"].peek()
    invalid = next(n for n in NS["PHASE03_NODES"] if n not in NS["PHASE03_ADJACENCY"][current])
    assert NS["phase03_dfs_choose_neighbor"](invalid) is False
    assert NS["phase03_dfs_stack"].to_list() == before_stack
    assert NS["phase03_dfs_visited"] == before_visited
    assert "ERRO" in NS["phase03_feedback"]


def test_dfs_rejects_already_visited_node():
    finish_bfs()
    NS["phase03_initialize_dfs"]()
    assert NS["phase03_dfs_choose_neighbor"]("A") is False
    assert "visitado" in NS["phase03_feedback"].lower()


def test_dfs_traverses_all_nodes_and_completes():
    finish_bfs()
    NS["phase03_initialize_dfs"]()
    safety = 0
    while not NS["phase03_dfs_completed"]:
        available = NS["phase03_dfs_available_neighbors"]()
        if available:
            result = NS["phase03_dfs_choose_neighbor"](available[0])
            assert result is True
        else:
            NS["phase03_dfs_auto_backtrack"]()
        safety += 1
        assert safety < 100, "DFS did not terminate; possible traversal/backtracking loop"
    assert set(NS["phase03_dfs_visited"]) == set(NS["PHASE03_NODES"])
    assert len(NS["phase03_dfs_visited"]) == len(NS["PHASE03_NODES"])


def test_dfs_backtracking_moves_to_previous_stack_node():
    finish_bfs()
    NS["phase03_initialize_dfs"]()
    # Advance by the first available neighbor until a dead end is reached.
    for _ in range(20):
        available = NS["phase03_dfs_available_neighbors"]()
        if available:
            NS["phase03_dfs_choose_neighbor"](available[0])
        else:
            before = NS["phase03_dfs_stack"].to_list()
            NS["phase03_dfs_auto_backtrack"]()
            after = NS["phase03_dfs_stack"].to_list()
            if len(after) < len(before):
                assert NS["phase03_dfs_stack"].peek() == after[-1] if after else True
                break
    else:
        # The map may not encounter a dead end on this deterministic route.
        assert NS["phase03_dfs_completed"] or NS["phase03_dfs_stack"].is_empty()

from tests.harness.phase03_loader import NS


def test_restart_resets_phase_state():
    NS["phase03_initialize"]()
    NS["phase03_ui_choose_bfs_node"]("A")
    NS["phase03_restart"]()
    assert NS["phase03_current_algorithm"] == "BFS"
    assert NS["phase03_bfs_visited"] == []
    assert NS["phase03_bfs_queue"].to_list() == ["A"]
    assert NS["phase03_dfs_visited"] == []
    assert not NS["phase03_bfs_completed"]
    assert not NS["phase03_dfs_completed"]
    assert not NS["phase03_completed"]


def test_hint_returns_text_and_changes_feedback():
    NS["phase03_initialize"]()
    hint = NS["phase03_get_hint"]()
    assert isinstance(hint, str)
    assert hint
    assert "DICA" in NS["phase03_feedback"]


def test_completion_query_false_then_true():
    NS["phase03_initialize"]()
    assert NS["phase03_is_completed"]() is False
    while not NS["phase03_bfs_completed"]:
        NS["phase03_ui_choose_bfs_node"](NS["phase03_bfs_expected_next"]())
    NS["phase03_initialize_dfs"]()
    while not NS["phase03_dfs_completed"]:
        available = NS["phase03_dfs_available_neighbors"]()
        if available:
            NS["phase03_dfs_choose_neighbor"](available[0])
        else:
            NS["phase03_dfs_auto_backtrack"]()
    assert NS["phase03_is_completed"]() is True

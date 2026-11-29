from tests.harness.phase04_loader import NS

store = NS["store"]
initialize = NS["phase04_initialize"]
insert_choice = NS["phase04_insert_choice"]
rotate = NS["phase04_execute_rotation"]
search_state = NS["phase04_search_state"]
search_input = NS["phase04_search_input"]
reset = NS["phase04_reset_challenge"]

ROOT = "ROOT"
LEFT = "LEFT"
RIGHT = "RIGHT"

def setup_function():
    initialize()

def test_initialize_resets_all_phase_state():
    store.phase04_progress = 5
    store.phase04_feedback = "old"
    initialize()
    assert store.phase04_tree is not None
    assert store.phase04_root is None
    assert store.phase04_progress == 0
    assert store.phase04_current_state == store.phase04_states[0]
    assert store.phase04_status == "EMPTY"
    assert store.phase04_search_result is None
    assert store.phase04_rotation_required is False

def test_first_state_must_be_root():
    insert_choice(LEFT)
    assert store.phase04_progress == 0
    assert store.phase04_tree.count() == 0
    assert "raiz" in store.phase04_message.lower()
    insert_choice(ROOT)
    assert store.phase04_progress == 1
    assert store.phase04_tree.root.key == 30

def test_wrong_insertion_side_does_not_advance():
    insert_choice(ROOT)
    insert_choice(RIGHT) # 20 must be left of 30
    assert store.phase04_progress == 1
    assert store.phase04_tree.count() == 1
    assert "incorreta" in store.phase04_feedback.lower()
    insert_choice(LEFT)
    assert store.phase04_progress == 2
    assert store.phase04_tree.inorder() == [20,30]

def test_insert_sequence_detects_ll_rotation():
    insert_choice(ROOT)
    insert_choice(LEFT)
    insert_choice(LEFT) # 10 creates LL at 30
    assert store.phase04_progress == 3
    assert store.phase04_rotation_required is True
    assert store.phase04_rotation_target == 30
    assert store.phase04_rotation_direction == "RIGHT"
    assert store.phase04_status == "NEEDS_ROTATION"

def test_pending_rotation_blocks_next_insert():
    insert_choice(ROOT)
    insert_choice(LEFT)
    insert_choice(LEFT)
    insert_choice(RIGHT)
    assert store.phase04_progress == 3
    assert store.phase04_tree.count() == 3
    assert "bloquead" in store.phase04_feedback.lower()

def test_wrong_rotation_keeps_rotation_pending():
    insert_choice(ROOT)
    insert_choice(LEFT)
    insert_choice(LEFT)
    rotate(LEFT)
    assert store.phase04_rotation_required is True
    assert store.phase04_tree.root.key == 30
    assert "incorreta" in store.phase04_feedback.lower()

def test_correct_right_rotation_unlocks_next_insert():
    insert_choice(ROOT)
    insert_choice(LEFT)
    insert_choice(LEFT)
    rotate(RIGHT)
    assert store.phase04_rotation_required is False
    assert store.phase04_tree.root.key == 20
    assert store.phase04_status == "ACTIVE"
    insert_choice(RIGHT) # 40 belongs to right of 20
    assert store.phase04_progress == 4
    assert store.phase04_tree.inorder() == [10,20,30,40]

def test_progression_sequence_all_states_and_rotations():
    # 30 root; 20 left; 10 left -> LL rotate right
    insert_choice(ROOT); insert_choice(LEFT); insert_choice(LEFT); rotate(RIGHT)
    # 40 right; 50 right from 30 -> RR at 30 rotate left
    insert_choice(RIGHT); insert_choice(RIGHT); rotate(LEFT)
    # 60 then 70 produce additional imbalance depending tree shape
    insert_choice(RIGHT)
    if store.phase04_rotation_required:
        rotate(store.phase04_rotation_direction)
    insert_choice(RIGHT)
    if store.phase04_rotation_required:
        rotate(store.phase04_rotation_direction)
    assert store.phase04_progress == 7
    assert store.phase04_current_state is None
    assert store.phase04_status == "COMPLETE"
    assert store.phase04_tree.count() == 7
    assert store.phase04_tree.inorder() == sorted(store.phase04_states)

def test_search_found_result_and_path():
    for key in [30,20,10]:
        store.phase04_tree.insert_bst(key)
    search_state(10)
    assert store.phase04_search_result["found"] is True
    assert store.phase04_search_result["path"] == [30,20,10]
    assert store.phase04_message == "Estado 10 encontrado."

def test_search_not_found_path():
    for key in [30,20,40]:
        store.phase04_tree.insert_bst(key)
    search_state(25)
    assert store.phase04_search_result["found"] is False
    assert store.phase04_search_result["path"] == [30,20]

def test_search_input_rejects_non_numeric():
    search_input("abc")
    assert store.phase04_search_result is None
    assert "numérica" in store.phase04_message.lower()

def test_search_input_accepts_numeric_string():
    for key in [30,20,40]:
        store.phase04_tree.insert_bst(key)
    search_input("40")
    assert store.phase04_search_result["found"] is True
    assert store.phase04_search_result["path"] == [30,40]

def test_reset_challenge_reinitializes():
    insert_choice(ROOT)
    insert_choice(LEFT)
    reset()
    assert store.phase04_progress == 0
    assert store.phase04_tree.count() == 0
    assert store.phase04_status == "EMPTY"

def test_helpers_for_empty_tree():
    assert NS["phase04_get_tree_height"]() == 0
    assert NS["phase04_get_node_count"]() == 0
    assert NS["phase04_get_root_balance"]() == 0
    assert NS["phase04_is_balanced"]() is True

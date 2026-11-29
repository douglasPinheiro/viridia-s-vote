import pytest
from tests.harness.phase04_loader import NS

Tree = NS["Phase04AVLTree"]
Node = NS["Phase04AVLNode"]

def make_tree(keys):
    tree = Tree()
    for key in keys:
        tree.insert_bst(key)
    return tree

def assert_bst(node, low=None, high=None):
    if node is None:
        return
    if low is not None:
        assert node.key > low
    if high is not None:
        assert node.key < high
    assert_bst(node.left, low, node.key)
    assert_bst(node.right, node.key, high)

def test_node_initial_state():
    node = Node(42)
    assert node.key == 42
    assert node.left is None and node.right is None
    assert node.height == 1

def test_empty_tree_properties():
    tree = Tree()
    assert tree.root is None
    assert tree.height(None) == 0
    assert tree.balance_factor(None) == 0
    assert tree.count() == 0
    assert tree.inorder() == []
    assert tree.visual_nodes() == []

def test_first_insert_becomes_root():
    tree = Tree()
    root, inserted = tree.insert_bst(30)
    assert inserted is True
    assert tree.root.key == 30
    assert root is tree.root
    assert tree.count() == 1

def test_bst_insert_order_and_inorder():
    tree = make_tree([30, 20, 10, 40, 50, 60, 70])
    assert tree.inorder() == [10,20,30,40,50,60,70]
    assert_bst(tree.root)

def test_duplicate_is_not_inserted():
    tree = make_tree([30,20,40])
    root, inserted = tree.insert_bst(20)
    assert inserted is False
    assert tree.count() == 3
    assert tree.inorder() == [20,30,40]

def test_height_updates_after_insertion():
    tree = make_tree([30,20,40,10])
    assert tree.root.height == 3
    assert tree.root.left.height == 2

def test_balance_factor_signs():
    tree = make_tree([30,20,10])
    assert tree.balance_factor(tree.root) == 2
    right = make_tree([10,20,30])
    assert right.balance_factor(right.root) == -2

def test_search_found_returns_node_and_path():
    tree = make_tree([30,20,10,40,50])
    node, path = tree.search(10)
    assert node is not None and node.key == 10
    assert path == [30,20,10]

def test_search_missing_returns_none_and_traversed_path():
    tree = make_tree([30,20,40])
    node, path = tree.search(25)
    assert node is None
    assert path == [30,20]

def test_rotate_right_preserves_bst_order():
    tree = make_tree([30,20,10])
    tree.root = tree.rotate_right(tree.root)
    assert tree.root.key == 20
    assert tree.root.left.key == 10
    assert tree.root.right.key == 30
    assert tree.inorder() == [10,20,30]

def test_rotate_left_preserves_bst_order():
    tree = make_tree([10,20,30])
    tree.root = tree.rotate_left(tree.root)
    assert tree.root.key == 20
    assert tree.root.left.key == 10
    assert tree.root.right.key == 30
    assert tree.inorder() == [10,20,30]

def test_rotation_no_op_when_required_child_missing():
    tree = make_tree([30])
    assert tree.rotate_right(tree.root) is tree.root
    assert tree.rotate_left(tree.root) is tree.root

def test_find_unbalanced_ll():
    tree = make_tree([30,20,10])
    assert tree.find_unbalanced_node() == (30, "RIGHT")

def test_find_unbalanced_rr():
    tree = make_tree([10,20,30])
    assert tree.find_unbalanced_node() == (10, "LEFT")

def test_find_unbalanced_returns_none_when_balanced():
    tree = make_tree([20,10,30])
    assert tree.find_unbalanced_node() == (None,None)

def test_rotate_at_key_reconnects_root_and_refreshes_heights():
    tree = make_tree([30,20,10])
    changed = tree.rotate_at_key(30,"RIGHT")
    assert changed is True
    assert tree.root.key == 20
    assert tree.root.height == 2
    assert tree.inorder() == [10,20,30]

def test_rotate_at_nonexistent_key_returns_false():
    tree = make_tree([20,10,30])
    assert tree.rotate_at_key(999,"LEFT") is False

def test_visual_nodes_contains_parent_side_depth_and_balance():
    tree = make_tree([20,10,30])
    nodes = tree.visual_nodes()
    by_key = {n["key"]: n for n in nodes}
    assert len(nodes) == 3
    assert by_key[20]["parent"] is None
    assert by_key[10]["parent"] == 20 and by_key[10]["side"] == "LEFT"
    assert by_key[30]["parent"] == 20 and by_key[30]["side"] == "RIGHT"
    assert by_key[10]["depth"] == 1
    assert all(0 <= n["x"] <= 1 for n in nodes)

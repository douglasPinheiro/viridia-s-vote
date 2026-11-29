from pathlib import Path
import pytest

from tests.harness.renpy_loader import load_init_python

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CANDIDATES = [
    PROJECT_ROOT / "game" / "python" / "phase_02" / "phase_02_structures.rpy",
    PROJECT_ROOT / "python" / "phase_02" / "phase_02_structures.rpy",
]
SOURCE = next((path for path in CANDIDATES if path.exists()), CANDIDATES[0])

@pytest.fixture(scope="module")
def structures():
    return load_init_python(SOURCE)

# ---------------- Queue (FIFO) ----------------

def test_queue_starts_empty(structures):
    queue = structures["Phase02Queue"]()
    assert queue.is_empty()
    assert queue.get_size() == 0
    assert queue.peek() is None
    assert queue.dequeue() is None


def test_queue_enqueue_dequeue_fifo(structures):
    queue = structures["Phase02Queue"]()
    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")
    assert queue.to_list() == ["A", "B", "C"]
    assert queue.dequeue() == "A"
    assert queue.dequeue() == "B"
    assert queue.dequeue() == "C"
    assert queue.is_empty()
    assert queue.get_size() == 0
    assert queue.front is None
    assert queue.rear is None


def test_queue_peek_does_not_remove(structures):
    queue = structures["Phase02Queue"]()
    queue.enqueue(10)
    assert queue.peek() == 10
    assert queue.get_size() == 1
    assert queue.to_list() == [10]


def test_queue_clear(structures):
    queue = structures["Phase02Queue"]()
    queue.enqueue(1)
    queue.enqueue(2)
    queue.clear()
    assert queue.is_empty()
    assert queue.get_size() == 0
    assert queue.front is None
    assert queue.rear is None
    assert queue.to_list() == []

# ---------------- Stack (LIFO) ----------------

def test_stack_starts_empty(structures):
    stack = structures["Phase02Stack"]()
    assert stack.is_empty()
    assert stack.get_size() == 0
    assert stack.peek() is None
    assert stack.pop() is None


def test_stack_push_pop_lifo(structures):
    stack = structures["Phase02Stack"]()
    stack.push("A")
    stack.push("B")
    stack.push("C")
    assert stack.to_list() == ["C", "B", "A"]
    assert stack.pop() == "C"
    assert stack.pop() == "B"
    assert stack.pop() == "A"
    assert stack.is_empty()
    assert stack.get_size() == 0


def test_stack_peek_does_not_remove(structures):
    stack = structures["Phase02Stack"]()
    stack.push(42)
    assert stack.peek() == 42
    assert stack.get_size() == 1
    assert stack.to_list() == [42]


def test_stack_clear(structures):
    stack = structures["Phase02Stack"]()
    stack.push(1)
    stack.push(2)
    stack.clear()
    assert stack.is_empty()
    assert stack.get_size() == 0
    assert stack.top is None
    assert stack.to_list() == []

# ---------------- Linked list ----------------

def test_linked_list_starts_empty(structures):
    linked = structures["Phase02LinkedList"]()
    assert linked.is_empty()
    assert linked.get_size() == 0
    assert linked.to_list() == []
    assert linked.get_at(0) is None
    assert linked.remove_at(0) is None


def test_linked_list_append_and_get(structures):
    linked = structures["Phase02LinkedList"]()
    linked.append("A")
    linked.append("B")
    linked.append("C")
    assert linked.to_list() == ["A", "B", "C"]
    assert linked.get_size() == 3
    assert linked.get_at(0) == "A"
    assert linked.get_at(1) == "B"
    assert linked.get_at(2) == "C"
    assert linked.get_at(-1) is None
    assert linked.get_at(3) is None


def test_linked_list_insert_at_beginning_middle_and_end(structures):
    linked = structures["Phase02LinkedList"]()
    assert linked.insert_at(0, "B")
    assert linked.insert_at(0, "A")
    assert linked.insert_at(2, "D")
    assert linked.insert_at(2, "C")
    assert linked.to_list() == ["A", "B", "C", "D"]
    assert linked.get_size() == 4
    assert linked.head.data == "A"
    assert linked.tail.data == "D"


@pytest.mark.parametrize("index", [-1, 2])
def test_linked_list_invalid_insert_does_not_mutate(structures, index):
    linked = structures["Phase02LinkedList"]()
    linked.append("A")
    before = linked.to_list()
    assert linked.insert_at(index, "X") is False
    assert linked.to_list() == before
    assert linked.get_size() == 1


def test_linked_list_remove_head_middle_tail(structures):
    linked = structures["Phase02LinkedList"]()
    for value in ["A", "B", "C", "D"]:
        linked.append(value)
    assert linked.remove_at(0) == "A"
    assert linked.remove_at(1) == "C"
    assert linked.remove_at(1) == "D"
    assert linked.to_list() == ["B"]
    assert linked.head.data == "B"
    assert linked.tail.data == "B"
    assert linked.get_size() == 1


def test_linked_list_remove_last_node_resets_head_and_tail(structures):
    linked = structures["Phase02LinkedList"]()
    linked.append("only")
    assert linked.remove_at(0) == "only"
    assert linked.is_empty()
    assert linked.head is None
    assert linked.tail is None
    assert linked.get_size() == 0


def test_linked_list_find(structures):
    linked = structures["Phase02LinkedList"]()
    for value in ["A", "B", "C"]:
        linked.append(value)
    assert linked.find("A") == 0
    assert linked.find("B") == 1
    assert linked.find("C") == 2
    assert linked.find("missing") == -1


def test_linked_list_clear(structures):
    linked = structures["Phase02LinkedList"]()
    linked.append(1)
    linked.append(2)
    linked.clear()
    assert linked.is_empty()
    assert linked.get_size() == 0
    assert linked.head is None
    assert linked.tail is None
    assert linked.to_list() == []

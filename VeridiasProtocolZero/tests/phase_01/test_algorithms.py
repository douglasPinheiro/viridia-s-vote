import copy
import random
import pytest
from tests.harness.phase01_loader import load_phase01

NS, SOURCE_PATH = load_phase01()
KEY = NS["phase01_key"]
SORTS = [NS["phase01_bubble_sort"], NS["phase01_merge_sort"], NS["phase01_quick_sort"]]

def record(identifier, zone, section, timestamp):
    return {"id": identifier, "zone": zone, "section": section, "timestamp": timestamp, "payload": f"data-{identifier}"}

def sample_records():
    return [
        record("R3", "B", 2, "2026-01-03T10:00:00"),
        record("R1", "A", 1, "2026-01-01T10:00:00"),
        record("R4", "B", 1, "2026-01-02T10:00:00"),
        record("R2", "A", 1, "2026-01-02T10:00:00"),
        record("R5", "A", 2, "2026-01-01T10:00:00"),
    ]

def assert_sorted(records):
    assert [KEY(r) for r in records] == sorted(KEY(r) for r in records)

@pytest.mark.parametrize("sort_fn", SORTS)
def test_empty_input(sort_fn):
    data=[]
    comparisons, movements=sort_fn(data)
    assert data == []
    assert comparisons == movements == 0

@pytest.mark.parametrize("sort_fn", SORTS)
def test_single_item(sort_fn):
    data=[record("ONE","A",1,"2026-01-01")]
    before=copy.deepcopy(data)
    comparisons,movements=sort_fn(data)
    assert data == before
    assert comparisons == movements == 0

@pytest.mark.parametrize("sort_fn", SORTS)
def test_composite_key_ordering(sort_fn):
    data=sample_records()
    sort_fn(data)
    assert_sorted(data)
    assert {r["id"] for r in data} == {"R1","R2","R3","R4","R5"}

@pytest.mark.parametrize("sort_fn", SORTS)
def test_preserves_record_content(sort_fn):
    data=sample_records()
    original={r["id"]:r.copy() for r in data}
    sort_fn(data)
    assert all(r == original[r["id"]] for r in data)

@pytest.mark.parametrize("sort_fn", SORTS)
def test_already_sorted_input(sort_fn):
    data=sorted(sample_records(), key=KEY)
    snapshot=copy.deepcopy(data)
    comparisons,movements=sort_fn(data)
    assert data == snapshot
    assert comparisons >= 0 and movements >= 0

@pytest.mark.parametrize("sort_fn", SORTS)
def test_reverse_order_input(sort_fn):
    data=sorted(sample_records(), key=KEY, reverse=True)
    sort_fn(data)
    assert_sorted(data)

@pytest.mark.parametrize("sort_fn", SORTS)
def test_duplicate_keys(sort_fn):
    a=record("D1","A",1,"2026-01-01T00:00:00")
    b=record("D2","A",1,"2026-01-01T00:00:00")
    data=[record("Z","B",2,"2026-01-03T00:00:00"), b, a]
    sort_fn(data)
    assert_sorted(data)
    assert len(data)==3
    assert {r["id"] for r in data}=={"Z","D1","D2"}

@pytest.mark.parametrize("sort_fn", SORTS)
def test_randomized_data(sort_fn):
    rng=random.Random(42)
    for _ in range(15):
        data=[record(str(i),rng.choice(["A","B","C"]),rng.randint(1,4),
                     f"2026-01-{rng.randint(1,28):02d}T00:00:00")
              for i in range(rng.randint(0,20))]
        sort_fn(data)
        assert_sorted(data)

def test_bubble_comparison_count_for_five_records():
    data=sample_records()
    comparisons,movements=NS["phase01_bubble_sort"](data)
    assert comparisons==10
    assert movements>=0 and movements%3==0

def test_merge_metrics_sanity():
    data=sample_records()
    comparisons,movements=NS["phase01_merge_sort"](data)
    assert comparisons>0
    assert movements==12  # total merged output elements for this 5-item split tree

def test_quick_metrics_sanity():
    data=sample_records()
    comparisons,movements=NS["phase01_quick_sort"](data)
    assert comparisons>0 and movements>=0

@pytest.mark.parametrize("generator_name", [
    "phase01_generate_bubble_steps", "phase01_generate_merge_steps", "phase01_generate_quick_steps"
])
def test_animation_steps_start_finish_and_sort(generator_name):
    steps,comparisons,movements=NS[generator_name](sample_records())
    assert steps[0]["type"]=="start"
    assert steps[-1]["type"]=="done"
    assert_sorted(steps[-1]["records"])
    assert comparisons>=0 and movements>=0

@pytest.mark.parametrize("generator_name", [
    "phase01_generate_bubble_steps", "phase01_generate_merge_steps", "phase01_generate_quick_steps"
])
def test_animation_does_not_mutate_input(generator_name):
    data=sample_records()
    snapshot=copy.deepcopy(data)
    NS[generator_name](data)
    assert data==snapshot

def test_create_step_copies_records():
    data=sample_records()
    step=NS["phase01_create_step"]("example",data)
    assert step["type"]=="example"
    assert step["indices"]==[]
    assert step["records"]==data
    assert step["records"] is not data
    assert step["records"][0] is not data[0]

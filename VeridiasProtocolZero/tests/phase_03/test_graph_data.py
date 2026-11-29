from tests.harness.phase03_loader import NS


def test_graph_has_expected_node_count():
    assert len(NS["PHASE03_NODES"]) == 8


def test_graph_has_at_least_ten_edges():
    edges = NS["PHASE03_EDGES"]
    assert len(edges) >= 10


def test_all_nodes_have_adjacency_entries():
    nodes = NS["PHASE03_NODES"]
    adjacency = NS["PHASE03_ADJACENCY"]
    assert set(nodes) == set(adjacency)


def test_adjacency_is_symmetric_for_undirected_graph():
    adjacency = NS["PHASE03_ADJACENCY"]
    for node, neighbors in adjacency.items():
        for neighbor in neighbors:
            assert node in adjacency[neighbor]


def test_no_self_loops_or_duplicate_neighbors():
    for node, neighbors in NS["PHASE03_ADJACENCY"].items():
        assert node not in neighbors
        assert len(neighbors) == len(set(neighbors))


def test_all_edges_reference_valid_nodes():
    nodes = set(NS["PHASE03_NODES"])
    for a, b in NS["PHASE03_EDGES"]:
        assert a in nodes and b in nodes

from src.calculations import haversine_distance


def test_haversine_same_point():
    distance = haversine_distance(44.0, 26.0, 44.0, 26.0)
    assert distance == 0


def test_haversine_one_degree():
    distance = haversine_distance(0, 0, 0, 1)
    assert round(distance, 1) == 111.2
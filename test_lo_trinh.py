from lo_trinh import Route


def tao(*diem):
    route = Route()
    for d in diem:
        route.append(d)
    return route


def test_lo_trinh_rong():
    route = Route()
    route.insert(0, "A")
    assert route.stops() == ["A"]
    assert route.moves == 0


def test_chen_khi_day():
    route = tao("A", "B", "C", "D")
    route.insert(1, "X")
    assert route.stops() == ["A", "X", "B", "C", "D"]
    assert route.moves == 3


def test_chi_so_am():
    route = tao("A", "B", "C")
    route.insert(-1, "X")
    assert route.stops() == ["A", "B", "X", "C"]
    route.insert(-99, "Y")
    assert route.stops() == ["Y", "A", "B", "X", "C"]


def test_chi_so_vuot():
    route = tao("A", "B")
    route.insert(99, "X")
    assert route.stops() == ["A", "B", "X"]
    assert route.moves == 0

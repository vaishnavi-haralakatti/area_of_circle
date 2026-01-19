# test_circle_area.py
from area import area_of_circle

def test_area1():
    assert round(area_of_circle(7), 2) == 153.94

def test_area2():
    assert round(area_of_circle(4), 2) == 50.27

def test_area3():
    assert round(area_of_circle(5), 2) == 78.54

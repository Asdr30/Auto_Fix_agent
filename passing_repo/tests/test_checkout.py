from checkout import final_total


def test_no_discount():
    assert final_total([100, 50]) == 150


def test_twenty_percent_discount():
    assert final_total([100, 50], 0.2) == 120


def test_empty_cart():
    assert final_total([], 0.2) == 0


def test_rounds_to_two_decimals():
    assert final_total([10.01], 0.1) == 9.01

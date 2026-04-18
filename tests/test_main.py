import pytest
from your_module import sliding_window_max_topping

def test_sliding_window_max_topping():
    toppings = [1, 2, 3, 4, 5]
    k = 3
    expected_result = [3, 4, 5]
    assert sliding_window_max_topping(toppings, k) == expected_result

def test_sliding_window_max_topping_empty_list():
    toppings = []
    k = 3
    expected_result = []
    assert sliding_window_max_topping(toppings, k) == expected_result

def test_sliding_window_max_topping_k_larger_than_list():
    toppings = [1, 2, 3]
    k = 5
    expected_result = [3]
    assert sliding_window_max_topping(toppings, k) == expected_result

def test_sliding_window_max_topping_k_equal_to_list_length():
    toppings = [1, 2, 3]
    k = 3
    expected_result = [3]
    assert sliding_window_max_topping(toppings, k) == expected_result

def test_sliding_window_max_topping_k_equal_to_one():
    toppings = [1, 2, 3]
    k = 1
    expected_result = [1, 2, 3]
    assert sliding_window_max_topping(toppings, k) == expected_result

from table import row_sums, column_sums, diagonal_pattern, transform


def test_basic():
    m = [[1, 2, 3], [4, 5, 6]]
    assert row_sums(m) == [6, 15]
    assert column_sums(m) == [5, 7, 9]


def test_single_element():
    assert row_sums([[7]]) == [7]
    assert column_sums([[7]]) == [7]
    assert diagonal_pattern(1) == [[0]]


def test_negative_and_zero():
    m = [[1], [-1], [0]]
    assert row_sums(m) == [1, -1, 0]
    assert column_sums(m) == [0]


def test_empty():
    assert row_sums([]) == []
    assert column_sums([]) == []
    assert transform([]) == []


def test_pattern_size_3():
    assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0]]


def test_transform_variant_1():
    m = [[-2, 0, 3], [4, -5, 6]]
    assert transform(m) == [[0, 0, 3], [4, 0, 6]]


def test_original_not_changed():
    m = [[-2, 0, 3], [4, -5, 6]]
    result = transform(m)
    result[0][0] = 100
    assert m == [[-2, 0, 3], [4, -5, 6]]
    assert result[0] is not m[0]


def test_functions_do_not_change_matrix():
    m = [[1, 2, 3], [4, 5, 6]]
    row_sums(m)
    column_sums(m)
    assert m == [[1, 2, 3], [4, 5, 6]]


def test_rows_independent_in_result():
    result = transform([[1, 2], [3, 4]])
    result[0][0] = 99
    assert result[1][0] == 3


if __name__ == "__main__":
    for name, func in list(globals().items()):
        if name.startswith("test_") and callable(func):
            func()
    print("Все проверки пройдены")

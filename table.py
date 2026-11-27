"""Функции для работы с прямоугольными таблицами (списками списков)."""

def row_sums(matrix):
    """Возвращает список сумм строк. Для [] возвращает []."""
    return [sum(row) for row in matrix]

def column_sums(matrix):
    """Возвращает список сумм столбцов. Для [] возвращает [].

    Матрица непустая, прямоугольная и имеет хотя бы один столбец.
    Число столбцов берётся из реальной длины строки, а не из числа строк.
    """
    if not matrix:
        return []
    columns = len(matrix[0])
    return [sum(row[column] for row in matrix) for column in range(columns)]


def diagonal_pattern(size):
    """Квадратная таблица size x size: 0 на главной диагонали,
    1 выше неё, 2 ниже неё."""
    result = []
    for row in range(size):
        new_row = []
        for column in range(size):
            if row == column:
                new_row.append(0)
            elif row < column:
                new_row.append(1)
            else:
                new_row.append(2)
        result.append(new_row)
    return result


def transform(matrix):
    """Вариант 1: отрицательные элементы заменяются нулями.

    Возвращает новую матрицу той же формы, исходная не меняется.
    Для [] возвращает [].
    """
    return [[0 if value < 0 else value for value in row] for row in matrix]

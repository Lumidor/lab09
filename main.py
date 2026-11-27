from table import row_sums, column_sums, diagonal_pattern, transform


def read_positive_int(prompt):
    """Запрашивает целое положительное число, пока ввод не станет корректным."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Нужно ввести целое число")
            continue
        if value <= 0:
            print("Число должно быть положительным")
            continue
        return value


def read_row(prompt, columns):
    """Читает строку из ровно `columns` целых чисел."""
    while True:
        try:
            row = [int(part) for part in input(prompt).split()]
        except ValueError:
            print("Допустимы только целые числа")
            continue
        if len(row) != columns:
            print(f"Нужно ровно {columns} чисел")
            continue
        return row


def read_matrix():
    rows = read_positive_int("Количество строк: ")
    columns = read_positive_int("Количество столбцов: ")
    matrix = []
    for _ in range(rows):
        matrix.append(read_row("Строка таблицы: ", columns))
    return matrix


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    matrix = read_matrix()

    print("Суммы строк:", *row_sums(matrix))
    print("Суммы столбцов:", *column_sums(matrix))

    size = read_positive_int("Размер диагонального узора: ")
    print_matrix(diagonal_pattern(size))

    # Индивидуальный вариант 1
    print("Исходная таблица:")
    print_matrix(matrix)
    print("Преобразованная таблица:")
    print_matrix(transform(matrix))


if __name__ == "__main__":
    main()

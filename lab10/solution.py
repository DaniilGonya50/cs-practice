import numpy as np


def make_table(rows: int, columns: int) -> list[list[int]]:
    """Создаёт таблицу размера rows x columns с числами по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int
) -> list[list[float]]:
    """Возвращает прямоугольный срез матрицы."""
    return np.array(matrix)[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(
    matrix: list[list[float]],
    row_start: int,
    row_stop: int,
    column_start: int,
    column_stop: int,
    value: float
) -> list[list[float]]:
    """В копии матрицы заменяет указанный прямоугольный срез одним значением."""
    result = np.array(matrix).copy()
    result[row_start:row_stop, column_start:column_stop] = value
    return result.tolist()


def matrix_vector_product(
    matrix: list[list[float]],
    vector: list[float]
) -> list[float]:
    """Умножает матрицу на вектор."""
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(
    left: list[list[float]],
    right: list[list[float]]
) -> list[list[float]]:
    """Выполняет матричное умножение left @ right."""
    return (np.array(left) @ np.array(right)).tolist()

"""
Лабораторная работа №4. Тестирование ПО
Модуль математических функций: math_functions.py

Содержит три сложные базовые математические функции:
1. simpson_integral: Численное интегрирование методом Симпсона (метод парабол).
2. newton_root: Численное вычисление корня n-й степени методом Ньютона-Рафсона.
3. matrix_determinant: Вычисление определителя квадратной матрицы методом Гаусса с частичным выбором главного элемента.
"""

from typing import Callable, Sequence


def simpson_integral(
    func: Callable[[float], float],
    a: float,
    b: float,
    n: int = 1000
) -> float:
    """
    Вычисляет определенный интеграл функции f(x) на отрезке [a, b] методом Симпсона (парабол).

    Формула Симпсона:
    I ≈ (h / 3) * [f(x_0) + 4*f(x_1) + 2*f(x_2) + 4*f(x_3) + ... + f(x_n)]
    где h = (b - a) / n, n - четное число подотрезков.

    :param func: Интегрируемая функция одного вещественного переменного.
    :param a: Нижний предел интегрирования.
    :param b: Верхний предел интегрирования.
    :param n: Количество отрезков разбиения (должно быть четным натуральным числом).
    :return: Значение определенного интеграла.
    :raises TypeError: Если параметры a, b или n имеют некорректный тип, либо func не вызывается.
    :raises ValueError: Если n не является положительным четным числом.
    """
    if not callable(func):
        raise TypeError("Параметр func должен быть вызываемым объектом (функцией).")
    if not isinstance(n, int):
        raise TypeError("Количество разбиений n должно быть целым числом.")
    if n <= 0 or n % 2 != 0:
        raise ValueError("Количество разбиений n должно быть положительным четным числом.")
    if not (isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError("Пределы интегрирования a и b должны быть числами.")

    if a == b:
        return 0.0

    # Если верхний предел меньше нижнего: инвертируем знак интеграла
    sign = 1.0
    if a > b:
        a, b = b, a
        sign = -1.0

    h = (b - a) / n
    total = func(a) + func(b)

    # Нечетные узлы: коэффициент 4
    for i in range(1, n, 2):
        total += 4.0 * func(a + i * h)

    # Четные узлы: коэффициент 2
    for i in range(2, n, 2):
        total += 2.0 * func(a + i * h)

    return sign * (h / 3.0) * total


def newton_root(
    val: float,
    n: int,
    eps: float = 1e-9,
    max_iter: int = 1000
) -> float:
    """
    Численно находит корень n-й степени из вещественного числа val методом Ньютона-Рафсона (касательных).

    Уравнение: x^n - val = 0.
    Итерационный шаг: x_{k+1} = (1 / n) * ((n - 1) * x_k + val / (x_k^(n - 1)))

    :param val: Подкоренное число.
    :param n: Степень корня (натуральное число >= 1).
    :param eps: Требуемая погрешность вычислений.
    :param max_iter: Максимальное количество итераций до ошибки сходимости.
    :return: Значение корня n-й степени.
    :raises TypeError: При несоответствии типов аргументов.
    :raises ValueError: Если степень корня n < 1, либо извлекается четный корень из отрицательного числа,
                        либо задана отрицательная погрешность eps.
    :raises RuntimeError: Если метод не сошелся за отведенное число итераций.
    """
    if not isinstance(n, int):
        raise TypeError("Степень корня n должна быть целым числом.")
    if n < 1:
        raise ValueError("Степень корня n должна быть натуральным числом (n >= 1).")
    if not isinstance(val, (int, float)):
        raise TypeError("Подкоренное значение val должно быть числом.")
    if not isinstance(eps, (int, float)) or eps <= 0:
        raise ValueError("Погрешность eps должна быть положительным числом.")

    # Точные граничные случаи
    if val == 0.0:
        return 0.0
    if n == 1:
        return float(val)

    # Проверка на четную степень из отрицательного числа
    if val < 0:
        if n % 2 == 0:
            raise ValueError(f"Нельзя извлечь корень четной степени {n} из отрицательного числа {val}.")
        # Для нечетной степени: root(val, n) = -root(-val, n)
        return -newton_root(-val, n, eps=eps, max_iter=max_iter)

    # Начальное приближение
    x = val if val > 1.0 else 1.0

    for _ in range(max_iter):
        x_next = (1.0 / n) * ((n - 1) * x + val / (x ** (n - 1)))
        if abs(x_next - x) < eps:
            return x_next
        x = x_next

    raise RuntimeError(f"Метод Ньютона не сошелся за {max_iter} итераций.")


def matrix_determinant(matrix: Sequence[Sequence[float]]) -> float:
    """
    Вычисляет определитель (детерминант) квадратной матрицы произвольного размера NxN
    методом исключения Гаусса с частичным выбором ведущего элемента по столбцу (Partial Pivoting).

    :param matrix: Двумерный массив чисел (список списков) размера N x N.
    :return: Вещественное значение определителя матрицы.
    :raises TypeError: Если входные данные не являются двумерным списком чисел.
    :raises ValueError: Если матрица пустая или не является квадратной.
    """
    if not isinstance(matrix, (list, tuple)):
        raise TypeError("Матрица должна быть списком строк.")

    n = len(matrix)
    if n == 0:
        raise ValueError("Матрица не может быть пустой.")

    # Валидация строк и элементов
    for row in matrix:
        if not isinstance(row, (list, tuple)):
            raise TypeError("Каждая строка матрицы должна быть последовательностью.")
        if len(row) != n:
            raise ValueError(f"Матрица должна быть квадратной. Ожидалось {n} колонок, получено {len(row)}.")
        for item in row:
            if not isinstance(item, (int, float)):
                raise TypeError(f"Элемент матрицы '{item}' не является числом.")

    # Создаем копию для преобразований с плавающей точкой
    a = [[float(val) for val in row] for row in matrix]

    det = 1.0

    for col in range(n):
        # Поиск максимального ведущего элемента в текущем столбце col (от col до n-1)
        pivot_row = col
        max_val = abs(a[col][col])
        for r in range(col + 1, n):
            if abs(a[r][col]) > max_val:
                max_val = abs(a[r][col])
                pivot_row = r

        # Если максимальный элемент равен нулю (с учетом погрешности), определитель равен нулю
        if max_val < 1e-12:
            return 0.0

        # Перестановка строк (меняет знак определителя)
        if pivot_row != col:
            a[col], a[pivot_row] = a[pivot_row], a[col]
            det *= -1.0

        pivot = a[col][col]
        det *= pivot

        # Исключение неизвестных для всех строк ниже ведущей
        for r in range(col + 1, n):
            factor = a[r][col] / pivot
            for c in range(col + 1, n):
                a[r][c] -= factor * a[col][c]
            a[r][col] = 0.0

    return det

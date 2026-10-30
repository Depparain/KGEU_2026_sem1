"""
Лабораторная работа №4. Тестирование ПО
Модульные тесты с использованием современного фреймворка Pytest: test_math_pytest.py

Запуск из терминала:
python -m pytest -v
"""

import math
import pytest
from math_functions import simpson_integral, newton_root, matrix_determinant


# ==============================================================================
# 1. ТЕСТЫ ДЛЯ ЧИСЛЕННОГО ИНТЕГРИРОВАНИЯ (simpson_integral)
# ==============================================================================

@pytest.mark.parametrize(
    "func, a, b, n, expected",
    [
        (lambda x: x ** 2, 0.0, 1.0, 100, 1.0 / 3.0),
        (math.sin, 0.0, math.pi, 200, 2.0),
        (math.exp, 0.0, 1.0, 100, math.e - 1.0),
        (lambda x: 3 * x ** 2 + 2 * x + 1, 0.0, 2.0, 100, 14.0),
        (lambda x: x ** 3, 2.0, 2.0, 50, 0.0),  # Совпадающие пределы
    ],
    ids=["integral_x^2", "integral_sin", "integral_exp", "integral_poly", "equal_bounds"]
)
def test_simpson_integral_precision(func, a, b, n, expected):
    """Параметризованный тест точности численного интегрирования методом Симпсона."""
    result = simpson_integral(func, a, b, n=n)
    assert result == pytest.approx(expected, abs=1e-5)


def test_simpson_reversed_bounds():
    """Тест инверсии пределов: интеграл от b до a равен -интегралу от a до b."""
    res_direct = simpson_integral(lambda x: 2 * x, 1.0, 5.0, n=50)
    res_reversed = simpson_integral(lambda x: 2 * x, 5.0, 1.0, n=50)
    assert res_direct == pytest.approx(-res_reversed, abs=1e-6)


@pytest.mark.parametrize("invalid_n", [0, -2, -10, 3, 5, 11])
def test_simpson_invalid_n_raises(invalid_n):
    """Количество подотрезков n должно быть строго положительным четным числом."""
    with pytest.raises(ValueError):
        simpson_integral(lambda x: x, 0.0, 1.0, n=invalid_n)


@pytest.mark.parametrize(
    "func, a, b, n",
    [
        ("not_callable", 0.0, 1.0, 100),
        (lambda x: x, "0", 1.0, 100),
        (lambda x: x, 0.0, "1", 100),
        (lambda x: x, 0.0, 1.0, 10.5),
    ]
)
def test_simpson_type_errors(func, a, b, n):
    """Некорректные типы аргументов должны вызывать TypeError."""
    with pytest.raises(TypeError):
        simpson_integral(func, a, b, n=n)


# ==============================================================================
# 2. ТЕСТЫ ДЛЯ КОРНЯ НЬЮТОНА (newton_root)
# ==============================================================================

@pytest.mark.parametrize(
    "val, n, expected",
    [
        (16.0, 2, 4.0),
        (2.0, 2, math.sqrt(2.0)),
        (27.0, 3, 3.0),
        (-8.0, 3, -2.0),
        (-32.0, 5, -2.0),
        (1024.0, 10, 2.0),
        (0.0001, 4, 0.1),
        (0.0, 2, 0.0),
        (1.0, 7, 1.0),
        (99.9, 1, 99.9),
    ],
    ids=["sqrt_16", "sqrt_2", "cbrt_27", "cbrt_-8", "fifth_root_-32", "10th_root", "float_val", "zero", "one", "deg_1"]
)
def test_newton_root_valid(val, n, expected):
    """Параметризованный тест вычисления корней различных степеней."""
    result = newton_root(val, n)
    assert result == pytest.approx(expected, abs=1e-7)


@pytest.mark.parametrize(
    "val, n",
    [
        (-4.0, 2),
        (-16.0, 4),
        (-1.0, 6),
    ],
    ids=["even_sqrt_neg", "even_4th_neg", "even_6th_neg"]
)
def test_newton_root_even_negative_raises(val, n):
    """Извлечение четного корня из отрицательного числа вызывает ValueError."""
    with pytest.raises(ValueError):
        newton_root(val, n)


@pytest.mark.parametrize("invalid_n", [0, -1, -5])
def test_newton_root_invalid_degree_raises(invalid_n):
    """Степень корня n < 1 вызывает ValueError."""
    with pytest.raises(ValueError):
        newton_root(16.0, invalid_n)


def test_newton_root_invalid_eps_raises():
    """Отрицательная или нулевая погрешность eps вызывает ValueError."""
    with pytest.raises(ValueError):
        newton_root(16.0, 2, eps=0.0)
    with pytest.raises(ValueError):
        newton_root(16.0, 2, eps=-1e-5)


@pytest.mark.parametrize(
    "val, n",
    [
        ("16", 2),
        (16.0, "2"),
        (16.0, 2.5),
    ]
)
def test_newton_root_type_errors(val, n):
    """Некорректные типы входных данных должны вызывать TypeError."""
    with pytest.raises(TypeError):
        newton_root(val, n)


# ==============================================================================
# 3. ТЕСТЫ ДЛЯ ОПРЕДЕЛИТЕЛЯ МАТРИЦЫ (matrix_determinant)
# ==============================================================================

@pytest.fixture
def matrix_3x3():
    """Фикстура: стандартная матрица 3x3 с известным определителем 22.0."""
    return [
        [1.0, 2.0, 3.0],
        [0.0, 4.0, 5.0],
        [1.0, 0.0, 6.0]
    ]


@pytest.fixture
def identity_4x4():
    """Фикстура: единичная матрица 4x4."""
    return [
        [1.0, 0.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 0.0, 1.0, 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ]


def test_matrix_determinant_1x1():
    """Определитель матрицы 1x1."""
    assert matrix_determinant([[9.5]]) == pytest.approx(9.5)
    assert matrix_determinant([[-4.2]]) == pytest.approx(-4.2)


def test_matrix_determinant_2x2():
    """Определитель матрицы 2x2: ad - bc."""
    mat = [[2.0, 5.0], [3.0, 1.0]]
    assert matrix_determinant(mat) == pytest.approx(2.0 * 1.0 - 5.0 * 3.0)  # -13.0


def test_matrix_determinant_3x3(matrix_3x3):
    """Определитель матрицы 3x3 с использованием фикстуры."""
    assert matrix_determinant(matrix_3x3) == pytest.approx(22.0, abs=1e-6)


def test_matrix_determinant_identity(identity_4x4):
    """Определитель единичной матрицы равен 1.0."""
    assert matrix_determinant(identity_4x4) == pytest.approx(1.0, abs=1e-6)


def test_matrix_determinant_singular():
    """Вырожденная матрица с линейно зависимыми строками имеет определитель 0.0."""
    singular = [
        [1.0, 2.0, 3.0],
        [2.0, 4.0, 6.0],  # пропорциональна строке 1
        [5.0, 6.0, 7.0]
    ]
    assert matrix_determinant(singular) == pytest.approx(0.0, abs=1e-6)


def test_matrix_determinant_empty_raises():
    """Пустая матрица вызывает ValueError."""
    with pytest.raises(ValueError):
        matrix_determinant([])


@pytest.mark.parametrize(
    "non_square",
    [
        [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]],  # 2x3
        [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]],  # 3x2
    ]
)
def test_matrix_determinant_non_square_raises(non_square):
    """Неквадратная матрица вызывает ValueError."""
    with pytest.raises(ValueError):
        matrix_determinant(non_square)


def test_matrix_determinant_type_error():
    """Нечисловые элементы вызывают TypeError."""
    with pytest.raises(TypeError):
        matrix_determinant([[1.0, "bad"], [3.0, 4.0]])
    with pytest.raises(TypeError):
        matrix_determinant("not_a_matrix")

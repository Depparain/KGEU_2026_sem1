"""
Лабораторная работа №4. Тестирование ПО
Модульные тесты с использованием Pytest: test_math_pytest.py

Запуск тестов:
python -m pytest -v test_math_pytest.py
"""

import math
import pytest
from math_functions import simpson_integral, newton_root, matrix_determinant


# ==============================================================================
# 1. ТЕСТЫ ДЛЯ ЧИСЛЕННОГО ИНТЕГРИРОВАНИЯ (simpson_integral)
# ==============================================================================

class TestSimpsonIntegral:
    """Набор тестов для численного интегрирования методом Симпсона."""

    @pytest.mark.parametrize(
        "case_id, func, a, b, n, expected",
        [
            ("Полином x^2 на [0, 1]", lambda x: x ** 2, 0.0, 1.0, 100, 1.0 / 3.0),
            ("Синус sin(x) на [0, pi]", math.sin, 0.0, math.pi, 200, 2.0),
            ("Экспонента e^x на [0, 1]", math.exp, 0.0, 1.0, 100, math.e - 1.0),
            ("Квадратичный полином 3x^2 + 2x + 1 на [0, 2]", lambda x: 3 * x ** 2 + 2 * x + 1, 0.0, 2.0, 100, 14.0),
            ("Случай совпадающих пределов a == b", lambda x: x ** 3, 2.5, 2.5, 50, 0.0),
        ]
    )
    def test_simpson_integral_precision(self, case_id, func, a, b, n, expected):
        result = simpson_integral(func, a, b, n=n)
        assert result == pytest.approx(expected, abs=1e-5)

    def test_simpson_reversed_bounds(self):
        res_direct = simpson_integral(lambda x: 2 * x, 1.0, 5.0, n=50)
        res_reversed = simpson_integral(lambda x: 2 * x, 5.0, 1.0, n=50)
        assert res_direct == pytest.approx(-res_reversed, abs=1e-6)

    @pytest.mark.parametrize("invalid_n", [0, -2, -10, 3, 5, 11])
    def test_simpson_invalid_n_raises(self, invalid_n):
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
    def test_simpson_type_errors(self, func, a, b, n):
        with pytest.raises(TypeError):
            simpson_integral(func, a, b, n=n)


# ==============================================================================
# 2. ТЕСТЫ ДЛЯ КОРНЯ НЬЮТОНА (newton_root)
# ==============================================================================

class TestNewtonRoot:
    """Набор тестов для вычисления корня n-й степени методом Ньютона-Рафсона."""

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
    def test_newton_root_valid(self, val, n, expected):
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
    def test_newton_root_even_negative_raises(self, val, n):
        with pytest.raises(ValueError):
            newton_root(val, n)

    @pytest.mark.parametrize("invalid_n", [0, -1, -5])
    def test_newton_root_invalid_degree_raises(self, invalid_n):
        with pytest.raises(ValueError):
            newton_root(16.0, invalid_n)

    def test_newton_root_invalid_eps_raises(self):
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
    def test_newton_root_type_errors(self, val, n):
        with pytest.raises(TypeError):
            newton_root(val, n)


# ==============================================================================
# 3. ТЕСТЫ ДЛЯ ОПРЕДЕЛИТЕЛЯ МАТРИЦЫ (matrix_determinant)
# ==============================================================================

class TestMatrixDeterminant:
    """Набор тестов для вычисления определителя матрицы методом Гаусса с частичным выбором ведущего элемента."""

    @pytest.fixture
    def matrix_3x3(self):
        """Фикстура матрицы 3x3 с определителем det = 22.0."""
        return [
            [1.0, 2.0, 3.0],
            [0.0, 4.0, 5.0],
            [1.0, 0.0, 6.0]
        ]

    @pytest.fixture
    def identity_4x4(self):
        """Фикстура единичной матрицы порядка 4x4."""
        return [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0]
        ]

    def test_matrix_determinant_1x1(self):
        assert matrix_determinant([[9.5]]) == pytest.approx(9.5)
        assert matrix_determinant([[-4.2]]) == pytest.approx(-4.2)

    def test_matrix_determinant_2x2(self):
        mat = [[2.0, 5.0], [3.0, 1.0]]
        assert matrix_determinant(mat) == pytest.approx(-13.0)

    def test_matrix_determinant_3x3(self, matrix_3x3):
        assert matrix_determinant(matrix_3x3) == pytest.approx(22.0, abs=1e-6)

    def test_matrix_determinant_identity(self, identity_4x4):
        assert matrix_determinant(identity_4x4) == pytest.approx(1.0, abs=1e-6)

    def test_matrix_determinant_singular(self):
        singular = [
            [1.0, 2.0, 3.0],
            [2.0, 4.0, 6.0],  # Вторая строка равна удвоенной первой
            [5.0, 6.0, 7.0]
        ]
        assert matrix_determinant(singular) == pytest.approx(0.0, abs=1e-6)

    def test_matrix_determinant_empty_raises(self):
        with pytest.raises(ValueError):
            matrix_determinant([])

    @pytest.mark.parametrize(
        "non_square",
        [
            [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]],  # 2x3
            [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]],  # 3x2
        ]
    )
    def test_matrix_determinant_non_square_raises(self, non_square):
        with pytest.raises(ValueError):
            matrix_determinant(non_square)

    def test_matrix_determinant_type_error(self):
        with pytest.raises(TypeError):
            matrix_determinant([[1.0, "bad"], [3.0, 4.0]])
        with pytest.raises(TypeError):
            matrix_determinant("not_a_matrix")

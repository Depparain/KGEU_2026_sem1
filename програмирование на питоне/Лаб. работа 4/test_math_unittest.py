"""
Лабораторная работа №4. Тестирование ПО
Модульные тесты с использованием стандартного фреймворка unittest: test_math_unittest.py

Запуск из терминала:
python -m unittest -v test_math_unittest.py
"""

import math
import unittest
from math_functions import simpson_integral, newton_root, matrix_determinant


class TestSimpsonIntegral(unittest.TestCase):
    """Набор тестов для численного интегрирования методом Симпсона."""

    def test_polynomial_integration(self):
        """Интеграл от f(x) = x^2 на [0, 1] равен 1/3."""
        res = simpson_integral(lambda x: x ** 2, 0.0, 1.0, n=100)
        self.assertAlmostEqual(res, 1.0 / 3.0, places=5)

    def test_trigonometric_integration(self):
        """Интеграл от sin(x) на [0, pi] равен 2.0."""
        res = simpson_integral(math.sin, 0.0, math.pi, n=200)
        self.assertAlmostEqual(res, 2.0, places=5)

    def test_exponential_integration(self):
        """Интеграл от e^x на [0, 1] равен e - 1."""
        res = simpson_integral(math.exp, 0.0, 1.0, n=100)
        self.assertAlmostEqual(res, math.e - 1.0, places=5)

    def test_equal_bounds(self):
        """Интеграл при совпадающих пределах a == b равен 0."""
        res = simpson_integral(lambda x: x ** 3 + 5, 2.5, 2.5)
        self.assertEqual(res, 0.0)

    def test_reversed_bounds(self):
        """Интеграл при b < a меняет знак на противоположный."""
        direct = simpson_integral(lambda x: 2 * x, 1.0, 4.0, n=100)
        reversed_int = simpson_integral(lambda x: 2 * x, 4.0, 1.0, n=100)
        self.assertAlmostEqual(direct, -reversed_int, places=5)

    def test_invalid_n_raises_value_error(self):
        """Нечетное или неположительное количество разбиений n вызывает ValueError."""
        with self.assertRaises(ValueError):
            simpson_integral(lambda x: x, 0, 1, n=5)  # нечетное n
        with self.assertRaises(ValueError):
            simpson_integral(lambda x: x, 0, 1, n=-2)  # отрицательное n
        with self.assertRaises(ValueError):
            simpson_integral(lambda x: x, 0, 1, n=0)   # ноль

    def test_invalid_types_raise_type_error(self):
        """Передача некорректных типов аргументов вызывает TypeError."""
        with self.assertRaises(TypeError):
            simpson_integral("not a function", 0, 1)
        with self.assertRaises(TypeError):
            simpson_integral(lambda x: x, "0", 1)
        with self.assertRaises(TypeError):
            simpson_integral(lambda x: x, 0, 1, n=10.5)


class TestNewtonRoot(unittest.TestCase):
    """Набор тестов для вычисления корня n-й степени методом Ньютона."""

    def test_square_roots(self):
        """Вычисление квадратных корней (n=2)."""
        self.assertAlmostEqual(newton_root(16.0, 2), 4.0, places=7)
        self.assertAlmostEqual(newton_root(2.0, 2), math.sqrt(2.0), places=7)

    def test_higher_degree_roots(self):
        """Вычисление корней высших степеней."""
        self.assertAlmostEqual(newton_root(27.0, 3), 3.0, places=7)
        self.assertAlmostEqual(newton_root(1024.0, 10), 2.0, places=7)
        self.assertAlmostEqual(newton_root(0.001, 3), 0.1, places=7)

    def test_odd_degree_negative_number(self):
        """Корень нечетной степени из отрицательного числа."""
        self.assertAlmostEqual(newton_root(-8.0, 3), -2.0, places=7)
        self.assertAlmostEqual(newton_root(-32.0, 5), -2.0, places=7)

    def test_edge_cases_zero_and_one(self):
        """Граничные случаи: 0, 1 и корень 1-й степени."""
        self.assertEqual(newton_root(0.0, 2), 0.0)
        self.assertAlmostEqual(newton_root(1.0, 5), 1.0, places=7)
        self.assertEqual(newton_root(42.5, 1), 42.5)

    def test_even_root_from_negative_raises_value_error(self):
        """Извлечение четного корня из отрицательного числа вызывает ValueError."""
        with self.assertRaises(ValueError):
            newton_root(-16.0, 2)
        with self.assertRaises(ValueError):
            newton_root(-1.0, 4)

    def test_invalid_parameters_raise_value_error(self):
        """Некорректная степень n < 1 или eps <= 0 вызывает ValueError."""
        with self.assertRaises(ValueError):
            newton_root(16.0, 0)
        with self.assertRaises(ValueError):
            newton_root(16.0, -2)
        with self.assertRaises(ValueError):
            newton_root(16.0, 2, eps=-0.01)

    def test_type_errors(self):
        """Передача нечисловых аргументов вызывает TypeError."""
        with self.assertRaises(TypeError):
            newton_root("16", 2)
        with self.assertRaises(TypeError):
            newton_root(16.0, 2.5)


class TestMatrixDeterminant(unittest.TestCase):
    """Набор тестов для вычисления определителя матрицы методом Гаусса."""

    def test_1x1_matrix(self):
        """Определитель матрицы 1x1 равен ее единственному элементу."""
        self.assertEqual(matrix_determinant([[7.5]]), 7.5)
        self.assertEqual(matrix_determinant([[-3.0]]), -3.0)

    def test_2x2_matrix(self):
        """Определитель матрицы 2x2: ad - bc."""
        mat = [[1.0, 2.0], [3.0, 4.0]]
        self.assertAlmostEqual(matrix_determinant(mat), -2.0, places=6)

    def test_3x3_matrix(self):
        """Определитель матрицы 3x3."""
        mat = [
            [1.0, 2.0, 3.0],
            [0.0, 4.0, 5.0],
            [1.0, 0.0, 6.0]
        ]
        # det = 1*(24 - 0) - 2*(0 - 5) + 3*(0 - 4) = 24 + 10 - 12 = 22.0
        self.assertAlmostEqual(matrix_determinant(mat), 22.0, places=6)

    def test_identity_matrix(self):
        """Определитель единичной матрицы любого порядка равен 1.0."""
        identity_4x4 = [
            [1.0, 0.0, 0.0, 0.0],
            [0.0, 1.0, 0.0, 0.0],
            [0.0, 0.0, 1.0, 0.0],
            [0.0, 0.0, 0.0, 1.0]
        ]
        self.assertAlmostEqual(matrix_determinant(identity_4x4), 1.0, places=6)

    def test_singular_matrix(self):
        """Определитель вырожденной матрицы (строка нулей или пропорциональные строки) равен 0.0."""
        # Вторая строка вдвое больше первой
        singular = [
            [1.0, 2.0, 3.0],
            [2.0, 4.0, 6.0],
            [7.0, 8.0, 9.0]
        ]
        self.assertAlmostEqual(matrix_determinant(singular), 0.0, places=6)

    def test_non_square_matrix_raises_value_error(self):
        """Неквадратная матрица вызывает ValueError."""
        with self.assertRaises(ValueError):
            matrix_determinant([[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]])

    def test_empty_matrix_raises_value_error(self):
        """Пустая матрица вызывает ValueError."""
        with self.assertRaises(ValueError):
            matrix_determinant([])

    def test_invalid_types_raise_type_error(self):
        """Нечисловые элементы вызывают TypeError."""
        with self.assertRaises(TypeError):
            matrix_determinant([[1.0, "two"], [3.0, 4.0]])
        with self.assertRaises(TypeError):
            matrix_determinant("not a matrix")


if __name__ == "__main__":
    unittest.main()

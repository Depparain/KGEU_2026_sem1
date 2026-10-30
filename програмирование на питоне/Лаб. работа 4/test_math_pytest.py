"""
Лабораторная работа №4. Тестирование ПО
Модульные тесты с использованием Pytest и Allure Report: test_math_pytest.py

Запуск с генерацией результатов Allure:
python -m pytest --alluredir=allure-results -v test_math_pytest.py

Генерация HTML-отчета:
allure generate allure-results --clean -o allure-report
"""

import math
import allure
import pytest
from math_functions import simpson_integral, newton_root, matrix_determinant


# ==============================================================================
# 1. ТЕСТЫ ДЛЯ ЧИСЛЕННОГО ИНТЕГРИРОВАНИЯ (simpson_integral)
# ==============================================================================

@allure.epic("Лабораторная работа №4: Тестирование ПО")
@allure.feature("Численное интегрирование (simpson_integral)")
class TestSimpsonIntegralAllure:
    """Набор тестов для численного интегрирования методом Симпсона."""

    @allure.story("Точность вычисления интегралов базовых функций")
    @allure.title("Интегрирование тестовой функции: {case_id}")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Проверка точности квадратурной формулы Симпсона на полиномах, тригонометрии и экспоненте.")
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
        with allure.step(f"Вычисление определенного интеграла на отрезке [{a}, {b}] с n={n}"):
            result = simpson_integral(func, a, b, n=n)
        with allure.step(f"Проверка соответствия результата ожидаемому значению {expected:.6f}"):
            assert result == pytest.approx(expected, abs=1e-5)

    @allure.story("Свойства определенного интеграла")
    @allure.title("Инверсия пределов интегрирования: int_b^a = -int_a^b")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Проверка смены знака интеграла при перестановке пределов интегрирования b < a.")
    def test_simpson_reversed_bounds(self):
        with allure.step("Вычисление прямого интеграла от 1.0 до 5.0"):
            res_direct = simpson_integral(lambda x: 2 * x, 1.0, 5.0, n=50)
        with allure.step("Вычисление обратного интеграла от 5.0 до 1.0"):
            res_reversed = simpson_integral(lambda x: 2 * x, 5.0, 1.0, n=50)
        with allure.step("Сравнение модулей и проверка противоположности знаков"):
            assert res_direct == pytest.approx(-res_reversed, abs=1e-6)

    @allure.story("Валидация граничных условий разбиения")
    @allure.title("Проверка генерации ValueError при нечетном или неположительном n={invalid_n}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("invalid_n", [0, -2, -10, 3, 5, 11])
    def test_simpson_invalid_n_raises(self, invalid_n):
        with allure.step(f"Попытка вызова с n={invalid_n} (ожидается ValueError)"):
            with pytest.raises(ValueError):
                simpson_integral(lambda x: x, 0.0, 1.0, n=invalid_n)

    @allure.story("Обработка некорректных типов данных")
    @allure.title("Генерация TypeError при нечисловых аргументах или невызываемом func")
    @allure.severity(allure.severity_level.MINOR)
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
        with allure.step("Проверка выброса TypeError"):
            with pytest.raises(TypeError):
                simpson_integral(func, a, b, n=n)


# ==============================================================================
# 2. ТЕСТЫ ДЛЯ КОРНЯ НЬЮТОНА (newton_root)
# ==============================================================================

@allure.epic("Лабораторная работа №4: Тестирование ПО")
@allure.feature("Численное извлечение корня (newton_root)")
class TestNewtonRootAllure:
    """Набор тестов для вычисления корня n-й степени методом Ньютона-Рафсона."""

    @allure.story("Вычисление корней различных степеней")
    @allure.title("Вычисление корня степени {n} из числа {val}")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("Проверка сходимости метода Ньютона к точному значению корня с погрешностью eps=1e-7.")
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
        with allure.step(f"Итерационный расчет корня: val={val}, degree={n}"):
            result = newton_root(val, n)
        with allure.step(f"Сравнение результата {result:.7f} с ожидаемым {expected:.7f}"):
            assert result == pytest.approx(expected, abs=1e-7)

    @allure.story("Ограничения вещественной области")
    @allure.title("Запрет извлечения четного корня n={n} из отрицательного числа {val}")
    @allure.severity(allure.severity_level.CRITICAL)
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
        with allure.step("Проверка выброса ValueError для четного корня отрицательного числа"):
            with pytest.raises(ValueError):
                newton_root(val, n)

    @allure.story("Валидация степени корня")
    @allure.title("Проверка генерации ValueError при натуральной степени n < 1 (n={invalid_n})")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("invalid_n", [0, -1, -5])
    def test_newton_root_invalid_degree_raises(self, invalid_n):
        with allure.step("Вызов newton_root с недопустимой степенью n"):
            with pytest.raises(ValueError):
                newton_root(16.0, invalid_n)

    @allure.story("Валидация точности вычислений")
    @allure.title("Проверка выброса ValueError при неположительном eps")
    @allure.severity(allure.severity_level.MINOR)
    def test_newton_root_invalid_eps_raises(self):
        with allure.step("Проверка с eps=0.0"):
            with pytest.raises(ValueError):
                newton_root(16.0, 2, eps=0.0)
        with allure.step("Проверка с отрицательным eps=-1e-5"):
            with pytest.raises(ValueError):
                newton_root(16.0, 2, eps=-1e-5)

    @allure.story("Обработка некорректных типов данных")
    @allure.title("Проверка генерации TypeError при передаче нечисловых параметров")
    @allure.severity(allure.severity_level.MINOR)
    @pytest.mark.parametrize(
        "val, n",
        [
            ("16", 2),
            (16.0, "2"),
            (16.0, 2.5),
        ]
    )
    def test_newton_root_type_errors(self, val, n):
        with allure.step("Проверка выброса TypeError"):
            with pytest.raises(TypeError):
                newton_root(val, n)


# ==============================================================================
# 3. ТЕСТЫ ДЛЯ ОПРЕДЕЛИТЕЛЯ МАТРИЦЫ (matrix_determinant)
# ==============================================================================

@allure.epic("Лабораторная работа №4: Тестирование ПО")
@allure.feature("Определитель матрицы (matrix_determinant)")
class TestMatrixDeterminantAllure:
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

    @allure.story("Определители матриц малых размерностей")
    @allure.title("Определитель матрицы 1x1")
    @allure.severity(allure.severity_level.NORMAL)
    def test_matrix_determinant_1x1(self):
        with allure.step("Матрица [[9.5]] -> det = 9.5"):
            assert matrix_determinant([[9.5]]) == pytest.approx(9.5)
        with allure.step("Матрица [[-4.2]] -> det = -4.2"):
            assert matrix_determinant([[-4.2]]) == pytest.approx(-4.2)

    @allure.story("Определители матриц малых размерностей")
    @allure.title("Определитель матрицы 2x2: ad - bc")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_matrix_determinant_2x2(self):
        mat = [[2.0, 5.0], [3.0, 1.0]]
        with allure.step("Вычисление определителя 2x2: 2*1 - 5*3 = -13.0"):
            assert matrix_determinant(mat) == pytest.approx(-13.0)

    @allure.story("Матрицы произвольного порядка NxN")
    @allure.title("Определитель матрицы 3x3 методом исключения Гаусса")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_matrix_determinant_3x3(self, matrix_3x3):
        with allure.step("Вычисление определителя 3x3 (ожидается 22.0)"):
            assert matrix_determinant(matrix_3x3) == pytest.approx(22.0, abs=1e-6)

    @allure.story("Специальные виды матриц")
    @allure.title("Определитель единичной матрицы 4x4 равен 1.0")
    @allure.severity(allure.severity_level.NORMAL)
    def test_matrix_determinant_identity(self, identity_4x4):
        with allure.step("Вычисление определителя единичной матрицы"):
            assert matrix_determinant(identity_4x4) == pytest.approx(1.0, abs=1e-6)

    @allure.story("Специальные виды матриц")
    @allure.title("Определитель вырожденной матрицы с линейно зависимыми строками равен 0.0")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_matrix_determinant_singular(self):
        singular = [
            [1.0, 2.0, 3.0],
            [2.0, 4.0, 6.0],  # Вторая строка равна удвоенной первой
            [5.0, 6.0, 7.0]
        ]
        with allure.step("Проверка равенства нулю определителя вырожденной матрицы"):
            assert matrix_determinant(singular) == pytest.approx(0.0, abs=1e-6)

    @allure.story("Валидация структуры матрицы")
    @allure.title("Проверка генерации ValueError для пустой матрицы")
    @allure.severity(allure.severity_level.NORMAL)
    def test_matrix_determinant_empty_raises(self):
        with allure.step("Попытка передачи пустого списка []"):
            with pytest.raises(ValueError):
                matrix_determinant([])

    @allure.story("Валидация структуры матрицы")
    @allure.title("Проверка генерации ValueError для неквадратной матрицы")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "non_square",
        [
            [[1.0, 2.0, 3.0], [4.0, 5.0, 6.0]],  # 2x3
            [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]],  # 3x2
        ]
    )
    def test_matrix_determinant_non_square_raises(self, non_square):
        with allure.step("Передача неквадратной матрицы (ожидается ValueError)"):
            with pytest.raises(ValueError):
                matrix_determinant(non_square)

    @allure.story("Обработка некорректных типов данных")
    @allure.title("Проверка генерации TypeError при нечисловых элементах")
    @allure.severity(allure.severity_level.MINOR)
    def test_matrix_determinant_type_error(self):
        with allure.step("Проверка с нечисловым элементом в строке"):
            with pytest.raises(TypeError):
                matrix_determinant([[1.0, "bad"], [3.0, 4.0]])
        with allure.step("Проверка с передачей строки вместо матрицы"):
            with pytest.raises(TypeError):
                matrix_determinant("not_a_matrix")

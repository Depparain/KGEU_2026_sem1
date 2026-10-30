import time

# ==============================================================================
# Задача 5 (исходный файл: laba1.13rukami.py)
# 1. Метод одногруппника (оригинальный расчет, вынесенный из блока print)
# ==============================================================================
def calculate_stats_peer(database):
    """
    Метод одногруппника:
    Расчет успеваемости с явным обращением к конкретным предметам
    ("АиП", "Информатика", "Физкультура"), конкатенацией списков оценок (+)
    и накоплением всех оценок группы в общий список group_all_grades.extend().
    """
    report = {}
    for group_name, students in database.items():
        group_all_grades = []
        students_report = []

        for student in students:
            fio = student["fio"]
            # Жесткая привязка к конкретным предметам
            grades_aip = student["grades"]["АиП"]
            grades_inf = student["grades"]["Информатика"]
            grades_fiz = student["grades"]["Физкультура"]

            # Конкатенация списков создает новый промежуточный список
            all_student_grades = grades_aip + grades_inf + grades_fiz
            student_avg = sum(all_student_grades) / len(all_student_grades)

            # Накопление всех оценок группы в большой список
            group_all_grades.extend(all_student_grades)

            students_report.append({
                "fio": fio,
                "grades": student["grades"],
                "avg": student_avg
            })

        group_avg = sum(group_all_grades) / len(group_all_grades)
        report[group_name] = {
            "students": students_report,
            "group_avg": group_avg
        }
    return report


# ==============================================================================
# 2. Оптимизированный метод (улучшенная версия)
# ==============================================================================
# Слабые места исходного кода:
# 1. Смешивание логики вычислений и форматированного вывода print() в консоль.
# 2. Хардкод названий предметов: при добавлении нового предмета код упадет с KeyError.
# 3. Избыточное выделение памяти: grades_aip + grades_inf + grades_fiz создает
#    лишние списки, а group_all_grades.extend() хранит все оценки группы в ОЗУ.
# 4. Риск ZeroDivisionError при отсутствии оценок.
#
# Мягкая оптимизация:
# - Генератор списка [g for sub in student["grades"].values() for g in sub]
#   обрабатывает любые дисциплины без привязки к названиям.
# - Накопление суммы и количества оценок группы через целочисленные счетчики
#   (O(1) доп. памяти), избавляя от разрастания group_all_grades.
# - Защита от деления на ноль.
# - Разделение логики: вычисления отдельно, вывод отчета отдельно.

def calculate_stats_optimized(database):
    """
    Оптимизированный метод:
    Динамически обрабатывает любые предметы, вычисляет плоский список оценок
    через list comprehension, накапливает среднее по группе через счетчики
    и защищен от ZeroDivisionError.
    """
    report = {}
    for group_name, students in database.items():
        group_total_sum = 0
        group_total_count = 0
        students_report = []

        for student in students:
            # Универсальное извлечение оценок по всем предметам
            all_grades = [g for sub in student["grades"].values() for g in sub]
            cnt = len(all_grades)
            st_sum = sum(all_grades)

            st_avg = (st_sum / cnt) if cnt > 0 else 0.0
            group_total_sum += st_sum
            group_total_count += cnt

            students_report.append({
                "fio": student["fio"],
                "grades": student["grades"],
                "avg": st_avg
            })

        group_avg = (group_total_sum / group_total_count) if group_total_count > 0 else 0.0
        report[group_name] = {
            "students": students_report,
            "group_avg": group_avg
        }
    return report


def print_performance_report(report):
    """
    Функция форматированного вывода отчета (в стиле исходной работы и Лабораторной №1).
    """
    print("=" * 80)
    print("ОТЧЕТ ОБ УСПЕВАЕМОСТИ СТУДЕНТОВ")
    print("=" * 80)

    for group_name, data in report.items():
        print(f"\n>>> {group_name.upper()} <<<")
        print("-" * 80)
        print(f"{'ФИО Студента':<18} | {'АиП':<12} | {'Информатика':<12} | {'Физкультура':<12} | {'Средний':<8}")
        print("-" * 80)

        for st in data["students"]:
            aip = " ".join(map(str, st["grades"].get("АиП", [])))
            inf = " ".join(map(str, st["grades"].get("Информатика", [])))
            fiz = " ".join(map(str, st["grades"].get("Физкультура", [])))
            print(f"{st['fio']:<18} | {aip:<12} | {inf:<12} | {fiz:<12} | {st['avg']:<8.2f}")

        print("-" * 80)
        print(f"Средняя успеваемость по {group_name}: {data['group_avg']:.2f}")
        print("-" * 80)


# ==============================================================================
# 3. Замер времени и тестирование (в стиле Лабораторной №1)
# ==============================================================================
if __name__ == "__main__":
    # База данных из исходного файла для демонстрации работы
    demo_database = {
        "Группа 1": [
            {
                "fio": "Иванов И. И.",
                "address": "ул. Ленина, д. 5",
                "phone": "+79991112233",
                "grades": {"АиП": [5, 4, 5, 5], "Информатика": [4, 4, 5, 4], "Физкультура": [5, 5, 5, 5]}
            },
            {
                "fio": "Петров П. П.",
                "address": "ул. Мира, д. 10",
                "phone": "+79992223344",
                "grades": {"АиП": [3, 4, 3, 4], "Информатика": [3, 3, 4, 4], "Физкультура": [4, 5, 4, 5]}
            }
        ],
        "Группа 2": [
            {
                "fio": "Сидоров С. С.",
                "address": "ул. Новая, д. 1",
                "phone": "+79993334455",
                "grades": {"АиП": [5, 5, 4, 5], "Информатика": [5, 5, 5, 5], "Физкультура": [3, 4, 4, 3]}
            },
            {
                "fio": "Кузнецов К. К.",
                "address": "ул. Садовая, д. 12",
                "phone": "+79994445566",
                "grades": {"АиП": [4, 3, 4, 3], "Информатика": [4, 4, 3, 4], "Физкультура": [5, 4, 5, 4]}
            }
        ]
    }

    # Печать красивого отчета по демонстрационным данным
    report_demo = calculate_stats_optimized(demo_database)
    print_performance_report(report_demo)

    # Генерация базы для стресс-теста (50 групп по 200 студентов = 10 000 записей)
    N_GROUPS = 50
    N_STUDENTS = 200
    print(f"\nГенерация стресс-теста: {N_GROUPS} групп по {N_STUDENTS} студентов ({N_GROUPS * N_STUDENTS} чел.)...")

    bench_database = {
        f"Группа {g}": [
            {
                "fio": f"Студент_{g}_{s}",
                "address": f"ул. Студенческая, д. {s}",
                "phone": f"+7999{g:03d}{s:04d}",
                "grades": {
                    "АиП": [5, 4, (s % 3) + 3, 5],
                    "Информатика": [4, (s % 2) + 4, 5, 4],
                    "Физкультура": [5, 5, 4, 5]
                }
            }
            for s in range(N_STUDENTS)
        ]
        for g in range(N_GROUPS)
    }

    print("Запуск расчетов успеваемости...\n")

    t0 = time.perf_counter()
    res1 = calculate_stats_peer(bench_database)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    res2 = calculate_stats_optimized(bench_database)
    time2 = time.perf_counter() - t0

    print(f"Время выполнения (Одногруппник: конкатенация + extend): {time1:.6f} сек")
    print(f"Время выполнения (Оптимизация: listcomp + счетчики)  : {time2:.6f} сек")
    if time2 > 0 and time1 > time2:
        speedup = (time1 - time2) / time1 * 100
        print(f"Прирост производительности: {speedup:.1f}%")

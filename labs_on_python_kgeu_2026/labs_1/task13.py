import time
from statistics import mean

def calculate_stats_basic(db):
    report = {}
    for group_name, students in db.items():
        group_total_sum = 0
        group_total_count = 0
        group_students_data = []
        
        for student_name, info in students.items():
            all_grades = []
            for subject, grades in info["grades"].items():
                all_grades.extend(grades)
            
            student_avg = sum(all_grades) / len(all_grades) if all_grades else 0
            group_total_sum += sum(all_grades)
            group_total_count += len(all_grades)
            
            group_students_data.append({
                "name": student_name,
                "address": info["address"],
                "phone": info["phone"],
                "grades": info["grades"],
                "avg": student_avg
            })
            
        group_avg = group_total_sum / group_total_count if group_total_count else 0
        report[group_name] = {
            "students": group_students_data,
            "group_avg": group_avg
        }
    return report

def calculate_stats_pythonic(db):
    report = {}
    for group_name, students in db.items():
        group_students_data = []
        all_group_grades = []
        
        for student_name, info in students.items():
            flat_grades = [g for sub_grades in info["grades"].values() for g in sub_grades]
            student_avg = mean(flat_grades) if flat_grades else 0
            all_group_grades.extend(flat_grades)
            
            group_students_data.append({
                "name": student_name,
                "address": info["address"],
                "phone": info["phone"],
                "grades": info["grades"],
                "avg": student_avg
            })
            
        report[group_name] = {
            "students": group_students_data,
            "group_avg": mean(all_group_grades) if all_group_grades else 0
        }
    return report

def print_table_report(report):
    print("=" * 95)
    print(f"{'ГРУППА / СТУДЕНТ':<25} | {'АЛГОРИТМЫ':<12} | {'ИНФОРМАТИКА':<12} | {'ФИЗКУЛЬТУРА':<12} | {'СР. СТЕДУЩ':<10}")
    print("=" * 95)
    for group, data in report.items():
        print(f"[{group}]")
        for st in data["students"]:
            alg = str(st["grades"].get("Алгоритмизация и программирование", []))
            inf = str(st["grades"].get("Информатика", []))
            pe = str(st["grades"].get("Физкультура", []))
            print(f"  {st['name']:<23} | {alg:<12} | {inf:<12} | {pe:<12} | {st['avg']:.2f}")
        print(f"--- Средний балл по группе {group}: {data['group_avg']:.2f} ---")
        print("-" * 95)

if __name__ == "__main__":
    # Генерация учебной базы данных на основе словаря
    db = {
        "ИУ-11": {
            "Иванов И.И.": {
                "address": "ул. Ленина, 10", "phone": "+79991112233",
                "grades": {"Алгоритмизация и программирование": [5, 4, 5, 5], "Информатика": [4, 4, 5, 4], "Физкультура": [5, 5, 5, 5]}
            },
            "Петров П.П.": {
                "address": "ул. Мира, 5", "phone": "+79992223344",
                "grades": {"Алгоритмизация и программирование": [3, 4, 3, 4], "Информатика": [3, 3, 4, 3], "Физкультура": [4, 4, 4, 4]}
            }
        },
        "ИУ-12": {
            "Сидоров С.С.": {
                "address": "пр. Победы, 15", "phone": "+79993334455",
                "grades": {"Алгоритмизация и программирование": [5, 5, 5, 4], "Информатика": [5, 4, 5, 5], "Физкультура": [5, 5, 4, 5]}
            },
            "Смирнова А.В.": {
                "address": "ул. Гагарина, 21", "phone": "+79994445566",
                "grades": {"Алгоритмизация и программирование": [4, 4, 4, 4], "Информатика": [4, 5, 4, 4], "Физкультура": [3, 4, 4, 4]}
            }
        }
    }

    print("Запуск расчетов успеваемости...\n")

    t0 = time.perf_counter()
    rep1 = calculate_stats_basic(db)
    time1 = time.perf_counter() - t0

    t0 = time.perf_counter()
    rep2 = calculate_stats_pythonic(db)
    time2 = time.perf_counter() - t0

    print_table_report(rep2)

    print(f"\nВремя выполнения (Базовый подход)   : {time1:.6f} сек")
    print(f"Время выполнения (Питонистичный)     : {time2:.6f} сек")

    
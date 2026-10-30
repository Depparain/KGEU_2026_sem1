database = {
    "Группа 1": [
        {
            "fio": "Иванов И. И.",
            "address": "ул. Ленина, д. 5",
            "phone": "+79991112233",
            "grades": {
                "АиП": [5, 4, 5, 5],
                "Информатика": [4, 4, 5, 4],
                "Физкультура": [5, 5, 5, 5]
            }
        },
        {
            "fio": "Петров П. П.",
            "address": "ул. Мира, д. 10",
            "phone": "+79992223344",
            "grades": {
                "АиП": [3, 4, 3, 4],
                "Информатика": [3, 3, 4, 4],
                "Физкультура": [4, 5, 4, 5]
            }
        }
    ],
    "Группа 2": [
        {
            "fio": "Сидоров С. С.",
            "address": "ул. Новая, д. 1",
            "phone": "+79993334455",
            "grades": {
                "АиП": [5, 5, 4, 5],
                "Информатика": [5, 5, 5, 5],
                "Физкультура": [3, 4, 4, 3]
            }
        },
        {
            "fio": "Кузнецов К. К.",
            "address": "ул. Садовая, д. 12",
            "phone": "+79994445566",
            "grades": {
                "АиП": [4, 3, 4, 3],
                "Информатика": [4, 4, 3, 4],
                "Физкультура": [5, 4, 5, 4]
            }
        }
    ]
}

print("=" * 80)
print("ОТЧЕТ ОБ УСПЕВАЕМОСТИ СТУДЕНТОВ")
print("=" * 80)

for group_name, students in database.items():
    print(f"\n>>> {group_name.upper()} <<<")
    
    print("-" * 80)
    print(f"{'ФИО Студента':<18} | {'АиП':<12} | {'Информатика':<12} | {'Физкультура':<12} | {'Средний балл':<10}")
    print("-" * 80)
    
    group_all_grades = []  
    
    for student in students:
        fio = student["fio"]
        grades_aip = student["grades"]["АиП"]
        grades_inf = student["grades"]["Информатика"]
        grades_fiz = student["grades"]["Физкультура"]
        
        str_aip = " ".join(map(str, grades_aip))
        str_inf = " ".join(map(str, grades_inf))
        str_fiz = " ".join(map(str, grades_fiz))
        
        all_student_grades = grades_aip + grades_inf + grades_fiz
        student_avg = sum(all_student_grades) / len(all_student_grades)
        
        group_all_grades.extend(all_student_grades)
        
        print(f"{fio:<18} | {str_aip:<12} | {str_inf:<12} | {str_fiz:<12} | {student_avg:<10.2f}")
    
    print("-" * 80)
    group_avg = sum(group_all_grades) / len(group_all_grades)
    print(f"Средняя успеваемость по {group_name}: {group_avg:.2f}")
    print("-" * 80)
"""Демонстрация работы с базой данных через низкоуровневый DB-API (чистый SQLite3).

Запуск:
    python main_sqlite.py
"""

import logging
import sys
from gradebook.config import CONFIG
from gradebook.db.raw_sqlite import SQLiteDatabaseManager
from gradebook.repositories.sqlite_repo import RawSQLiteGradebookRepository
from gradebook.services.analytics import GradebookAnalyticsService
from seed_data import seed_gradebook

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("gradebook.sqlite_demo")


def run_sqlite_demonstration() -> None:
    """Полный жизненный цикл работы с БД через сырой SQL и DB-API 2.0."""
    logger.info("=== Запуск демонстрации 1: Низкоуровневый DB-API SQLite ===")

    # 1. Удаление старой БД (если существовала) для чистоты эксперимента
    if CONFIG.sqlite_raw_db_path.exists():
        CONFIG.sqlite_raw_db_path.unlink()
        logger.info("Предыдущая тестовая база данных удалена: %s", CONFIG.sqlite_raw_db_path)

    # 2. Инициализация менеджера и схемы
    db_manager = SQLiteDatabaseManager(CONFIG.sqlite_raw_db_path)
    db_manager.initialize_schema()

    # 3. Репозиторий и первичное наполнение
    repo = RawSQLiteGradebookRepository(db_manager)
    seed_gradebook(repo)

    # 4. Аналитический сервис
    analytics = GradebookAnalyticsService(repo)

    print("\n" + "=" * 80)
    print("1. СПИСОК АКАДЕМИЧЕСКИХ ГРУПП И СТУДЕНТОВ")
    print("=" * 80)
    groups = repo.list_groups()
    for g in groups:
        students = repo.list_students_by_group(g.name)
        print(f"\nГруппа: {g.name} (Факультет: {g.faculty}) — Студентов: {len(students)}")
        for s in students:
            print(f"  • ID={s.id:<2} | {s.full_name:<20} | Email: {s.email}")

    print("\n" + "=" * 80)
    print("2. АНАЛИТИКА УСПЕВАЕМОСТИ УЧЕБНЫХ ГРУПП (GPA)")
    print("=" * 80)
    for g in groups:
        group_stats = analytics.get_group_analytics(g.name)
        print(f"\nСтатистика по группе '{g.name}':")
        print(f"  Средний балл группы (GPA): {group_stats['group_average_gpa']:.2f}")
        print("  Рейтинг студентов группы:")
        for rank, st_gpa in enumerate(group_stats["students_ranking"], 1):
            print(f"    {rank}. {st_gpa.full_name:<18} -> GPA: {st_gpa.gpa:.2f} (оценок: {st_gpa.total_grades})")

    print("\n" + "=" * 80)
    print("3. ПЕРСОНАЛЬНАЯ ВЕДОМОСТЬ СТУДЕНТА (Орехов К.В.)")
    print("=" * 80)
    orekhov = [s for s in repo.list_all_students() if "Орехов" in s.full_name][0]
    report_card = analytics.get_student_report_card(orekhov.id)
    print(f"Студент: {report_card['full_name']} | Группа: {report_card['group_name']}")
    print(f"Общий средний балл (GPA): {report_card['overall_gpa']:.2f} (всего оценок: {report_card['total_grades_count']})")
    print("Успеваемость по предметам:")
    for subj, avg_m in report_card["subject_averages"].items():
        print(f"  • {subj:<35} -> Средний балл: {avg_m:.2f}")
    print("История полученных оценок:")
    for g in report_card["detailed_grades"]:
        print(f"  [{g.grade_date}] {g.subject_title:<32} | {g.control_type.value:<25} -> {g.grade}")

    print("\n" + "=" * 80)
    print("4. СВОДНЫЕ ПОКАЗАТЕЛИ КАЧЕСТВА ПО ДИСЦИПЛИНАМ")
    print("=" * 80)
    subjects_perf = analytics.get_all_subjects_summary()
    header = f"{'Дисциплина':<35} | {'Преподаватель':<22} | {'Ср.балл':<7} | {'5':<3} | {'4':<3} | {'3':<3} | {'2':<3}"
    print(header)
    print("-" * len(header))
    for sp in subjects_perf:
        print(
            f"{sp.subject_title:<35} | {sp.teacher_name:<22} | {sp.average_grade:<7.2f} | "
            f"{sp.excellent_count:<3} | {sp.good_count:<3} | {sp.satisfactory_count:<3} | {sp.debt_count:<3}"
        )

    print("\n" + "=" * 80)
    print("5. АКАДЕМИЧЕСКИЕ ЗАДОЛЖЕННОСТИ (Оценка '2')")
    print("=" * 80)
    debts = analytics.get_academic_debts_report()
    if debts:
        for d in debts:
            subjs = ", ".join(d["unresolved_subjects"])
            print(f"  [!] {d['full_name']} (Группа {d['group_name']}): {d['debts_count']} долг(а) по: {subjs}")
    else:
        print("  Задолженностей не обнаружено.")

    print("\n" + "=" * 80)
    print("6. ОБЩИЙ РЕЙТИНГ СТУДЕНТОВ (ТОП-5)")
    print("=" * 80)
    top_students = repo.get_top_students(limit=5)
    for i, top in enumerate(top_students, 1):
        print(f"  {i}. {top.full_name:<18} | Группа: {top.group_name:<10} | GPA: {top.gpa:.2f}")

    print("\n" + "=" * 80)
    logger.info("Демонстрация работы с SQLite через чистый SQL успешно завершена.")


if __name__ == "__main__":
    run_sqlite_demonstration()

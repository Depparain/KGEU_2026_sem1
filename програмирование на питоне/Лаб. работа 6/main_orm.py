"""Демонстрация работы с базой данных через современный ORM SQLAlchemy 2.0.

Запуск:
    python main_orm.py
"""

import logging
import sys
from gradebook.config import CONFIG
from gradebook.db.orm_engine import ORMDatabaseManager, create_sqlite_engine
from gradebook.repositories.orm_repo import SQLAlchemyGradebookRepository
from gradebook.services.analytics import GradebookAnalyticsService
from seed_data import seed_gradebook

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("gradebook.orm_demo")


def run_orm_demonstration() -> None:
    """Полный жизненный цикл работы с БД через SQLAlchemy 2.0 ORM."""
    logger.info("=== Запуск демонстрации 2: Объектно-реляционное отображение (SQLAlchemy 2.0) ===")

    # 1. Очистка старой базы данных ORM для изолированности
    if CONFIG.sqlite_orm_db_path.exists():
        CONFIG.sqlite_orm_db_path.unlink()
        logger.info("Предыдущая ORM база данных удалена: %s", CONFIG.sqlite_orm_db_path)

    # 2. Инициализация движка и создание схемы через метаданные моделей
    engine = create_sqlite_engine(CONFIG.sqlite_orm_url)
    db_manager = ORMDatabaseManager(engine)
    db_manager.initialize_schema()

    # 3. Репозиторий и первичное наполнение сущностями
    repo = SQLAlchemyGradebookRepository(db_manager)
    seed_gradebook(repo)

    # 4. Аналитический сервис
    analytics = GradebookAnalyticsService(repo)

    print("\n" + "=" * 80)
    print("1. СТРУКТУРА ОРМ-СУЩНОСТЕЙ: ГРУППЫ И СТУДЕНТЫ")
    print("=" * 80)
    groups = repo.list_groups()
    for g in groups:
        students = repo.list_students_by_group(g.name)
        print(f"\nГруппа ORM: '{g.name}' ({g.faculty}) -> Зарегистрировано: {len(students)} чел.")
        for s in students:
            print(f"  • [ID={s.id:<2}] {s.full_name:<20} | email: {s.email}")

    print("\n" + "=" * 80)
    print("2. АНАЛИТИКА УСПЕВАЕМОСТИ УЧЕБНЫХ ГРУПП (ЧЕРЕЗ ORM SELECT/FUNC)")
    print("=" * 80)
    for g in groups:
        group_stats = analytics.get_group_analytics(g.name)
        print(f"\nУчебная группа '{g.name}':")
        print(f"  Средний балл группы (Group GPA): {group_stats['group_average_gpa']:.2f}")
        print("  Рейтинг успеваемости:")
        for rank, st_gpa in enumerate(group_stats["students_ranking"], 1):
            print(f"    #{rank} {st_gpa.full_name:<18} -> GPA: {st_gpa.gpa:.2f}")

    print("\n" + "=" * 80)
    print("3. ПЕРСОНАЛЬНЫЙ ТАБЕЛЬ УСПЕВАЕМОСТИ (Орехов К.В.)")
    print("=" * 80)
    orekhov = [s for s in repo.list_all_students() if "Орехов" in s.full_name][0]
    report_card = analytics.get_student_report_card(orekhov.id)
    print(f"Студент: {report_card['full_name']} (Группа: {report_card['group_name']})")
    print(f"Итоговый GPA: {report_card['overall_gpa']:.2f} (всего сданных работ: {report_card['total_grades_count']})")
    print("Средний балл по отдельным предметам:")
    for subj, avg_m in report_card["subject_averages"].items():
        print(f"  • {subj:<35} -> {avg_m:.2f}")
    print("Детализация записей журнала:")
    for g in report_card["detailed_grades"]:
        print(f"  [{g.grade_date}] {g.subject_title:<32} | {g.control_type.value:<25} -> {g.grade}")

    print("\n" + "=" * 80)
    print("4. СВОДНАЯ СТАТИСТИКА ПО ДИСЦИПЛИНАМ (ORM CASE/SUM/AVG)")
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
    logger.info("Демонстрация работы с SQLAlchemy 2.0 успешно завершена.")


if __name__ == "__main__":
    run_orm_demonstration()

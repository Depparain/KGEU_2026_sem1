"""Набор автоматизированных тестов (Pytest) для проверки репозиториев, транзакций и аналитики."""

import os
import tempfile
from datetime import date
from pathlib import Path
import pytest
import sqlite3

from gradebook.db.orm_engine import ORMDatabaseManager, create_sqlite_engine
from gradebook.db.raw_sqlite import SQLiteDatabaseManager
from gradebook.exceptions import DuplicateEntityError
from gradebook.models.domain import ControlType, GradeDTO
from gradebook.repositories.orm_repo import SQLAlchemyGradebookRepository
from gradebook.repositories.sqlite_repo import RawSQLiteGradebookRepository
from gradebook.services.analytics import GradebookAnalyticsService
from seed_data import seed_gradebook


@pytest.fixture
def temp_sqlite_db():
    """Фикстура изолированной базы данных SQLite DB-API."""
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)
    manager = SQLiteDatabaseManager(db_path)
    manager.initialize_schema()
    yield manager
    if db_path.exists():
        try:
            db_path.unlink()
        except PermissionError:
            pass


@pytest.fixture
def temp_orm_db():
    """Фикстура изолированной базы данных SQLAlchemy ORM."""
    with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
        db_path = Path(f.name)
    engine = create_sqlite_engine(f"sqlite:///{db_path.as_posix()}")
    manager = ORMDatabaseManager(engine)
    manager.initialize_schema()
    yield manager
    if db_path.exists():
        try:
            db_path.unlink()
        except PermissionError:
            pass


@pytest.fixture(params=["sqlite", "orm"])
def repository(request, temp_sqlite_db, temp_orm_db):
    """Параметризованная фикстура для сквозного тестирования обеих реализаций репозитория."""
    if request.param == "sqlite":
        repo = RawSQLiteGradebookRepository(temp_sqlite_db)
    else:
        repo = SQLAlchemyGradebookRepository(temp_orm_db)
    seed_gradebook(repo)
    return repo


class TestGradebookDataIntegrity:
    """Тестирование реляционной целостности, ограничений и транзакций."""

    def test_unique_group_name_constraint(self, repository):
        """Проверка невозможности добавления дубликата названия группы."""
        with pytest.raises(DuplicateEntityError):
            repository.add_group("ИИНм-2-26", "Дублирующий факультет")

    def test_unique_subject_title_constraint(self, repository):
        """Проверка уникальности названия учебной дисциплины."""
        with pytest.raises(DuplicateEntityError):
            repository.add_subject("Программирование на Python", "Другой лектор", 1)

    def test_foreign_key_student_cascade(self, temp_sqlite_db):
        """Проверка работы внешних ключей: удаление группы удаляет ее студентов."""
        repo = RawSQLiteGradebookRepository(temp_sqlite_db)
        gid = repo.add_group("ТЕСТ-ГРУППА", "Факультет")
        sid = repo.add_student("Тестовый Студент", gid)
        assert repo.get_student_by_id(sid) is not None

        # Удаляем группу
        with temp_sqlite_db.transaction() as conn:
            conn.execute("DELETE FROM groups WHERE id = ?", (gid,))

        # Студент должен быть удален каскадно
        assert repo.get_student_by_id(sid) is None

    def test_grade_check_constraint_range(self, temp_sqlite_db):
        """Проверка CHECK-ограничения на диапазон оценок [2, 5]."""
        with pytest.raises(sqlite3.IntegrityError):
            with temp_sqlite_db.transaction() as conn:
                conn.execute(
                    "INSERT INTO grades (student_id, subject_id, grade, control_type, grade_date) VALUES (?, ?, ?, ?, ?)",
                    (1, 1, 6, "Экзамен", "2026-11-13")  # Оценка 6 недопустима
                )


class TestGradebookAnalytics:
    """Тестирование аналитического слоя и расчетных алгоритмов успеваемости."""

    def test_student_orekhov_gpa(self, repository):
        """Проверка расчета среднего балла студента Орехова К.В."""
        students = repository.list_all_students()
        orekhov = next(s for s in students if "Орехов" in s.full_name)
        gpa_info = repository.calculate_student_gpa(orekhov.id)

        assert gpa_info is not None
        assert gpa_info.total_grades == 9
        assert gpa_info.gpa == pytest.approx(4.89, abs=0.01)

    def test_group_gpa_calculation(self, repository):
        """Проверка расчета среднего балла академической группы ИИНм-2-26."""
        group_gpa = repository.calculate_group_gpa("ИИНм-2-26")
        assert group_gpa == pytest.approx(4.21, abs=0.02)

    def test_debtors_detection(self, repository):
        """Проверка алгоритма выявления академических задолженностей."""
        debtors = repository.find_debtors()
        debtor_names = {d.full_name for d in debtors}
        assert "Морозов А.В." in debtor_names
        assert "Ковалев С.В." in debtor_names
        assert "Орехов К.В." not in debtor_names

    def test_subject_performance_statistics(self, repository):
        """Проверка расчета распределения оценок по дисциплине."""
        sub = repository.get_subject_by_title("Программирование на Python")
        assert sub is not None
        perf = repository.get_subject_performance(sub.id)

        assert perf.average_grade == pytest.approx(4.20, abs=0.02)
        assert perf.excellent_count == 7
        assert perf.good_count == 4
        assert perf.satisfactory_count == 4
        assert perf.debt_count == 0
        assert perf.total_records == 15

    def test_top_students_ranking(self, repository):
        """Проверка ранжирования студентов по убыванию GPA."""
        top5 = repository.get_top_students(limit=5)
        assert len(top5) == 5
        # Проверяем невозрастающий порядок среднего балла
        gpas = [s.gpa for s in top5]
        assert gpas == sorted(gpas, reverse=True)
        assert top5[0].gpa >= 4.8

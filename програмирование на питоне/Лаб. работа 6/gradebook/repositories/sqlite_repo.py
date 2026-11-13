"""Реализация репозитория на основе чистого SQL и стандартного модуля sqlite3."""

import sqlite3
from datetime import datetime
from typing import List, Optional

from gradebook.db.raw_sqlite import SQLiteDatabaseManager
from gradebook.exceptions import (
    DuplicateEntityError,
    GroupNotFoundError,
    StudentNotFoundError,
    SubjectNotFoundError,
)
from gradebook.models.domain import (
    ControlType,
    GradeDTO,
    GroupDTO,
    StudentDTO,
    StudentGPA,
    SubjectDTO,
    SubjectPerformance,
)
from gradebook.repositories.base import IGradebookRepository


class RawSQLiteGradebookRepository(IGradebookRepository):
    """Репозиторий данных на основе прямого взаимодействия с SQLite (DB-API)."""

    def __init__(self, db_manager: SQLiteDatabaseManager) -> None:
        self.db_manager = db_manager

    # --- Группы ---
    def add_group(self, name: str, faculty: str) -> int:
        query = "INSERT INTO groups (name, faculty) VALUES (?, ?)"
        try:
            with self.db_manager.transaction() as conn:
                cursor = conn.execute(query, (name, faculty))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise DuplicateEntityError(f"Группа '{name}' уже существует.") from e

    def get_group_by_name(self, name: str) -> Optional[GroupDTO]:
        query = "SELECT id, name, faculty FROM groups WHERE name = ?"
        with self.db_manager.transaction() as conn:
            row = conn.execute(query, (name,)).fetchone()
            if not row:
                return None
            return GroupDTO(id=row["id"], name=row["name"], faculty=row["faculty"])

    def list_groups(self) -> List[GroupDTO]:
        query = "SELECT id, name, faculty FROM groups ORDER BY name"
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query).fetchall()
            return [GroupDTO(id=r["id"], name=r["name"], faculty=r["faculty"]) for r in rows]

    # --- Студенты ---
    def add_student(self, full_name: str, group_id: int, email: Optional[str] = None) -> int:
        query = "INSERT INTO students (full_name, group_id, email) VALUES (?, ?, ?)"
        try:
            with self.db_manager.transaction() as conn:
                cursor = conn.execute(query, (full_name, group_id, email))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise DuplicateEntityError(f"Ошибка сохранения студента '{full_name}': нарушение ограничений целостности.") from e

    def get_student_by_id(self, student_id: int) -> Optional[StudentDTO]:
        query = """
        SELECT s.id, s.full_name, s.group_id, s.email, s.enrollment_year, g.name AS group_name
        FROM students s
        JOIN groups g ON s.group_id = g.id
        WHERE s.id = ?
        """
        with self.db_manager.transaction() as conn:
            row = conn.execute(query, (student_id,)).fetchone()
            if not row:
                return None
            return StudentDTO(
                id=row["id"],
                full_name=row["full_name"],
                group_id=row["group_id"],
                email=row["email"],
                enrollment_year=row["enrollment_year"],
                group_name=row["group_name"],
            )

    def list_students_by_group(self, group_name: str) -> List[StudentDTO]:
        query = """
        SELECT s.id, s.full_name, s.group_id, s.email, s.enrollment_year, g.name AS group_name
        FROM students s
        JOIN groups g ON s.group_id = g.id
        WHERE g.name = ?
        ORDER BY s.full_name
        """
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query, (group_name,)).fetchall()
            return [
                StudentDTO(
                    id=r["id"],
                    full_name=r["full_name"],
                    group_id=r["group_id"],
                    email=r["email"],
                    enrollment_year=r["enrollment_year"],
                    group_name=r["group_name"],
                )
                for r in rows
            ]

    def list_all_students(self) -> List[StudentDTO]:
        query = """
        SELECT s.id, s.full_name, s.group_id, s.email, s.enrollment_year, g.name AS group_name
        FROM students s
        JOIN groups g ON s.group_id = g.id
        ORDER BY g.name, s.full_name
        """
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query).fetchall()
            return [
                StudentDTO(
                    id=r["id"],
                    full_name=r["full_name"],
                    group_id=r["group_id"],
                    email=r["email"],
                    enrollment_year=r["enrollment_year"],
                    group_name=r["group_name"],
                )
                for r in rows
            ]

    # --- Дисциплины ---
    def add_subject(self, title: str, teacher_name: str, semester: int) -> int:
        query = "INSERT INTO subjects (title, teacher_name, semester) VALUES (?, ?, ?)"
        try:
            with self.db_manager.transaction() as conn:
                cursor = conn.execute(query, (title, teacher_name, semester))
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise DuplicateEntityError(f"Дисциплина '{title}' уже существует.") from e

    def get_subject_by_title(self, title: str) -> Optional[SubjectDTO]:
        query = "SELECT id, title, teacher_name, semester FROM subjects WHERE title = ?"
        with self.db_manager.transaction() as conn:
            row = conn.execute(query, (title,)).fetchone()
            if not row:
                return None
            return SubjectDTO(
                id=row["id"],
                title=row["title"],
                teacher_name=row["teacher_name"],
                semester=row["semester"],
            )

    def list_subjects(self) -> List[SubjectDTO]:
        query = "SELECT id, title, teacher_name, semester FROM subjects ORDER BY semester, title"
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query).fetchall()
            return [
                SubjectDTO(
                    id=r["id"],
                    title=r["title"],
                    teacher_name=r["teacher_name"],
                    semester=r["semester"],
                )
                for r in rows
            ]

    # --- Оценки ---
    def add_grade(self, grade: GradeDTO) -> int:
        query = """
        INSERT INTO grades (student_id, subject_id, grade, control_type, grade_date)
        VALUES (?, ?, ?, ?, ?)
        """
        try:
            with self.db_manager.transaction() as conn:
                cursor = conn.execute(
                    query,
                    (
                        grade.student_id,
                        grade.subject_id,
                        grade.grade,
                        grade.control_type.value,
                        grade.grade_date.isoformat(),
                    ),
                )
                return cursor.lastrowid
        except sqlite3.IntegrityError as e:
            raise DuplicateEntityError(
                f"Оценка для студента id={grade.student_id} по дисциплине id={grade.subject_id} "
                f"за дату {grade.grade_date} уже зафиксирована."
            ) from e

    def list_student_grades(self, student_id: int) -> List[GradeDTO]:
        query = """
        SELECT g.id, g.student_id, g.subject_id, g.grade, g.control_type, g.grade_date,
               s.full_name AS student_name, sub.title AS subject_title
        FROM grades g
        JOIN students s ON g.student_id = s.id
        JOIN subjects sub ON g.subject_id = sub.id
        WHERE g.student_id = ?
        ORDER BY g.grade_date DESC
        """
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query, (student_id,)).fetchall()
            return [
                GradeDTO(
                    id=r["id"],
                    student_id=r["student_id"],
                    subject_id=r["subject_id"],
                    grade=r["grade"],
                    control_type=ControlType(r["control_type"]),
                    grade_date=datetime.strptime(r["grade_date"], "%Y-%m-%d").date(),
                    student_name=r["student_name"],
                    subject_title=r["subject_title"],
                )
                for r in rows
            ]

    # --- Аналитика ---
    def calculate_student_gpa(self, student_id: int) -> Optional[StudentGPA]:
        query = """
        SELECT s.id, s.full_name, grp.name AS group_name,
               COALESCE(AVG(g.grade), 0.0) AS gpa,
               COUNT(g.id) AS total_grades
        FROM students s
        JOIN groups grp ON s.group_id = grp.id
        LEFT JOIN grades g ON s.id = g.student_id
        WHERE s.id = ?
        GROUP BY s.id
        """
        with self.db_manager.transaction() as conn:
            row = conn.execute(query, (student_id,)).fetchone()
            if not row:
                return None
            return StudentGPA(
                student_id=row["id"],
                full_name=row["full_name"],
                group_name=row["group_name"],
                gpa=round(float(row["gpa"]), 2),
                total_grades=row["total_grades"],
            )

    def calculate_group_gpa(self, group_name: str) -> float:
        query = """
        SELECT COALESCE(AVG(g.grade), 0.0) AS group_gpa
        FROM grades g
        JOIN students s ON g.student_id = s.id
        JOIN groups grp ON s.group_id = grp.id
        WHERE grp.name = ?
        """
        with self.db_manager.transaction() as conn:
            row = conn.execute(query, (group_name,)).fetchone()
            if not row:
                return 0.0
            return round(float(row["group_gpa"]), 2)

    def get_top_students(self, limit: int = 5) -> List[StudentGPA]:
        query = """
        SELECT s.id, s.full_name, grp.name AS group_name,
               AVG(g.grade) AS gpa,
               COUNT(g.id) AS total_grades
        FROM students s
        JOIN groups grp ON s.group_id = grp.id
        JOIN grades g ON s.id = g.student_id
        GROUP BY s.id
        HAVING COUNT(g.id) > 0
        ORDER BY gpa DESC, s.full_name ASC
        LIMIT ?
        """
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query, (limit,)).fetchall()
            return [
                StudentGPA(
                    student_id=r["id"],
                    full_name=r["full_name"],
                    group_name=r["group_name"],
                    gpa=round(float(r["gpa"]), 2),
                    total_grades=r["total_grades"],
                )
                for r in rows
            ]

    def get_subject_performance(self, subject_id: int) -> SubjectPerformance:
        query_sub = "SELECT id, title, teacher_name FROM subjects WHERE id = ?"
        query_stats = """
        SELECT
            COALESCE(AVG(grade), 0.0) AS avg_grade,
            COUNT(id) AS total,
            SUM(CASE WHEN grade = 5 THEN 1 ELSE 0 END) AS cnt_5,
            SUM(CASE WHEN grade = 4 THEN 1 ELSE 0 END) AS cnt_4,
            SUM(CASE WHEN grade = 3 THEN 1 ELSE 0 END) AS cnt_3,
            SUM(CASE WHEN grade = 2 THEN 1 ELSE 0 END) AS cnt_2
        FROM grades
        WHERE subject_id = ?
        """
        with self.db_manager.transaction() as conn:
            sub_row = conn.execute(query_sub, (subject_id,)).fetchone()
            if not sub_row:
                raise SubjectNotFoundError(f"Дисциплина id={subject_id} не найдена.")

            stats = conn.execute(query_stats, (subject_id,)).fetchone()
            return SubjectPerformance(
                subject_id=sub_row["id"],
                subject_title=sub_row["title"],
                teacher_name=sub_row["teacher_name"],
                average_grade=round(float(stats["avg_grade"]), 2),
                total_records=stats["total"],
                excellent_count=stats["cnt_5"] or 0,
                good_count=stats["cnt_4"] or 0,
                satisfactory_count=stats["cnt_3"] or 0,
                debt_count=stats["cnt_2"] or 0,
            )

    def find_debtors(self) -> List[StudentDTO]:
        query = """
        SELECT DISTINCT s.id, s.full_name, s.group_id, s.email, s.enrollment_year, g.name AS group_name
        FROM students s
        JOIN groups g ON s.group_id = g.id
        JOIN grades grd ON s.id = grd.student_id
        WHERE grd.grade = 2
        ORDER BY g.name, s.full_name
        """
        with self.db_manager.transaction() as conn:
            rows = conn.execute(query).fetchall()
            return [
                StudentDTO(
                    id=r["id"],
                    full_name=r["full_name"],
                    group_id=r["group_id"],
                    email=r["email"],
                    enrollment_year=r["enrollment_year"],
                    group_name=r["group_name"],
                )
                for r in rows
            ]

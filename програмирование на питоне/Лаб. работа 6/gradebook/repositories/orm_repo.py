"""Реализация репозитория на основе ORM SQLAlchemy 2.0 с типизацией и Mapped-сущностями."""

from typing import List, Optional
from sqlalchemy import case, desc, distinct, func, select
from sqlalchemy.orm import joinedload

from gradebook.db.orm_engine import ORMDatabaseManager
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
from gradebook.models.orm import GradeModel, GroupModel, StudentModel, SubjectModel
from gradebook.repositories.base import IGradebookRepository


class SQLAlchemyGradebookRepository(IGradebookRepository):
    """Репозиторий данных на основе современного ORM-подхода SQLAlchemy 2.0."""

    def __init__(self, db_manager: ORMDatabaseManager) -> None:
        self.db_manager = db_manager

    # --- Группы ---
    def add_group(self, name: str, faculty: str) -> int:
        with self.db_manager.session_scope() as session:
            existing = session.scalar(select(GroupModel).where(GroupModel.name == name))
            if existing:
                raise DuplicateEntityError(f"Группа '{name}' уже зарегистрирована в системе.")
            group = GroupModel(name=name, faculty=faculty)
            session.add(group)
            session.flush()
            return group.id

    def get_group_by_name(self, name: str) -> Optional[GroupDTO]:
        with self.db_manager.session_scope() as session:
            group = session.scalar(select(GroupModel).where(GroupModel.name == name))
            if not group:
                return None
            return GroupDTO(id=group.id, name=group.name, faculty=group.faculty)

    def list_groups(self) -> List[GroupDTO]:
        with self.db_manager.session_scope() as session:
            groups = session.scalars(select(GroupModel).order_by(GroupModel.name)).all()
            return [GroupDTO(id=g.id, name=g.name, faculty=g.faculty) for g in groups]

    # --- Студенты ---
    def add_student(self, full_name: str, group_id: int, email: Optional[str] = None) -> int:
        with self.db_manager.session_scope() as session:
            student = StudentModel(
                full_name=full_name,
                group_id=group_id,
                email=email,
                enrollment_year=2026
            )
            session.add(student)
            session.flush()
            return student.id

    def get_student_by_id(self, student_id: int) -> Optional[StudentDTO]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(StudentModel)
                .options(joinedload(StudentModel.group))
                .where(StudentModel.id == student_id)
            )
            student = session.scalar(stmt)
            if not student:
                return None
            return StudentDTO(
                id=student.id,
                full_name=student.full_name,
                group_id=student.group_id,
                email=student.email,
                enrollment_year=student.enrollment_year,
                group_name=student.group.name if student.group else None,
            )

    def list_students_by_group(self, group_name: str) -> List[StudentDTO]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(StudentModel)
                .join(GroupModel)
                .where(GroupModel.name == group_name)
                .order_by(StudentModel.full_name)
            )
            students = session.scalars(stmt).all()
            return [
                StudentDTO(
                    id=s.id,
                    full_name=s.full_name,
                    group_id=s.group_id,
                    email=s.email,
                    enrollment_year=s.enrollment_year,
                    group_name=group_name,
                )
                for s in students
            ]

    def list_all_students(self) -> List[StudentDTO]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(StudentModel)
                .options(joinedload(StudentModel.group))
                .order_by(StudentModel.full_name)
            )
            students = session.scalars(stmt).all()
            return [
                StudentDTO(
                    id=s.id,
                    full_name=s.full_name,
                    group_id=s.group_id,
                    email=s.email,
                    enrollment_year=s.enrollment_year,
                    group_name=s.group.name if s.group else None,
                )
                for s in students
            ]

    # --- Дисциплины ---
    def add_subject(self, title: str, teacher_name: str, semester: int) -> int:
        with self.db_manager.session_scope() as session:
            existing = session.scalar(select(SubjectModel).where(SubjectModel.title == title))
            if existing:
                raise DuplicateEntityError(f"Дисциплина '{title}' уже существует.")
            subject = SubjectModel(title=title, teacher_name=teacher_name, semester=semester)
            session.add(subject)
            session.flush()
            return subject.id

    def get_subject_by_title(self, title: str) -> Optional[SubjectDTO]:
        with self.db_manager.session_scope() as session:
            subject = session.scalar(select(SubjectModel).where(SubjectModel.title == title))
            if not subject:
                return None
            return SubjectDTO(
                id=subject.id,
                title=subject.title,
                teacher_name=subject.teacher_name,
                semester=subject.semester,
            )

    def list_subjects(self) -> List[SubjectDTO]:
        with self.db_manager.session_scope() as session:
            subjects = session.scalars(
                select(SubjectModel).order_by(SubjectModel.semester, SubjectModel.title)
            ).all()
            return [
                SubjectDTO(
                    id=sub.id,
                    title=sub.title,
                    teacher_name=sub.teacher_name,
                    semester=sub.semester,
                )
                for sub in subjects
            ]

    # --- Оценки ---
    def add_grade(self, grade: GradeDTO) -> int:
        with self.db_manager.session_scope() as session:
            model = GradeModel(
                student_id=grade.student_id,
                subject_id=grade.subject_id,
                grade=grade.grade,
                control_type=grade.control_type,
                grade_date=grade.grade_date,
            )
            session.add(model)
            session.flush()
            return model.id

    def list_student_grades(self, student_id: int) -> List[GradeDTO]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(GradeModel)
                .options(joinedload(GradeModel.student), joinedload(GradeModel.subject))
                .where(GradeModel.student_id == student_id)
                .order_by(desc(GradeModel.grade_date))
            )
            grades = session.scalars(stmt).all()
            return [
                GradeDTO(
                    id=g.id,
                    student_id=g.student_id,
                    subject_id=g.subject_id,
                    grade=g.grade,
                    control_type=g.control_type,
                    grade_date=g.grade_date,
                    student_name=g.student.full_name if g.student else None,
                    subject_title=g.subject.title if g.subject else None,
                )
                for g in grades
            ]

    # --- Аналитика ---
    def calculate_student_gpa(self, student_id: int) -> Optional[StudentGPA]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(
                    StudentModel.id,
                    StudentModel.full_name,
                    GroupModel.name.label("group_name"),
                    func.coalesce(func.avg(GradeModel.grade), 0.0).label("gpa"),
                    func.count(GradeModel.id).label("total_grades"),
                )
                .join(GroupModel, StudentModel.group_id == GroupModel.id)
                .outerjoin(GradeModel, StudentModel.id == GradeModel.student_id)
                .where(StudentModel.id == student_id)
                .group_by(StudentModel.id, GroupModel.name)
            )
            row = session.execute(stmt).first()
            if not row:
                return None
            return StudentGPA(
                student_id=row.id,
                full_name=row.full_name,
                group_name=row.group_name,
                gpa=round(float(row.gpa), 2),
                total_grades=row.total_grades,
            )

    def calculate_group_gpa(self, group_name: str) -> float:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(func.coalesce(func.avg(GradeModel.grade), 0.0))
                .select_from(GradeModel)
                .join(StudentModel, GradeModel.student_id == StudentModel.id)
                .join(GroupModel, StudentModel.group_id == GroupModel.id)
                .where(GroupModel.name == group_name)
            )
            val = session.scalar(stmt)
            return round(float(val or 0.0), 2)

    def get_top_students(self, limit: int = 5) -> List[StudentGPA]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(
                    StudentModel.id,
                    StudentModel.full_name,
                    GroupModel.name.label("group_name"),
                    func.avg(GradeModel.grade).label("gpa"),
                    func.count(GradeModel.id).label("total_grades"),
                )
                .join(GroupModel, StudentModel.group_id == GroupModel.id)
                .join(GradeModel, StudentModel.id == GradeModel.student_id)
                .group_by(StudentModel.id, GroupModel.name)
                .having(func.count(GradeModel.id) > 0)
                .order_by(desc("gpa"), StudentModel.full_name)
                .limit(limit)
            )
            rows = session.execute(stmt).all()
            return [
                StudentGPA(
                    student_id=r.id,
                    full_name=r.full_name,
                    group_name=r.group_name,
                    gpa=round(float(r.gpa), 2),
                    total_grades=r.total_grades,
                )
                for r in rows
            ]

    def get_subject_performance(self, subject_id: int) -> SubjectPerformance:
        with self.db_manager.session_scope() as session:
            subject = session.scalar(select(SubjectModel).where(SubjectModel.id == subject_id))
            if not subject:
                raise SubjectNotFoundError(f"Дисциплина id={subject_id} не найдена.")

            stmt = (
                select(
                    func.coalesce(func.avg(GradeModel.grade), 0.0).label("avg_grade"),
                    func.count(GradeModel.id).label("total"),
                    func.sum(case((GradeModel.grade == 5, 1), else_=0)).label("cnt_5"),
                    func.sum(case((GradeModel.grade == 4, 1), else_=0)).label("cnt_4"),
                    func.sum(case((GradeModel.grade == 3, 1), else_=0)).label("cnt_3"),
                    func.sum(case((GradeModel.grade == 2, 1), else_=0)).label("cnt_2"),
                )
                .where(GradeModel.subject_id == subject_id)
            )
            row = session.execute(stmt).first()
            return SubjectPerformance(
                subject_id=subject.id,
                subject_title=subject.title,
                teacher_name=subject.teacher_name,
                average_grade=round(float(row.avg_grade or 0.0), 2),
                total_records=row.total or 0,
                excellent_count=row.cnt_5 or 0,
                good_count=row.cnt_4 or 0,
                satisfactory_count=row.cnt_3 or 0,
                debt_count=row.cnt_2 or 0,
            )

    def find_debtors(self) -> List[StudentDTO]:
        with self.db_manager.session_scope() as session:
            stmt = (
                select(StudentModel)
                .distinct()
                .options(joinedload(StudentModel.group))
                .join(GradeModel, StudentModel.id == GradeModel.student_id)
                .where(GradeModel.grade == 2)
                .order_by(StudentModel.full_name)
            )
            debtors = session.scalars(stmt).unique().all()
            return [
                StudentDTO(
                    id=s.id,
                    full_name=s.full_name,
                    group_id=s.group_id,
                    email=s.email,
                    enrollment_year=s.enrollment_year,
                    group_name=s.group.name if s.group else None,
                )
                for s in debtors
            ]

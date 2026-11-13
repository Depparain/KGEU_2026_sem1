"""Декларативные ORM-модели SQLAlchemy 2.0 с типизацией Mapped."""

from datetime import date
from typing import List, Optional
from sqlalchemy import (
    CheckConstraint,
    Date,
    Enum,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from gradebook.models.domain import ControlType


class Base(DeclarativeBase):
    """Базовый декларативный класс моделей SQLAlchemy."""


class GroupModel(Base):
    """Таблица академических групп."""

    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(30), unique=True, nullable=False, index=True)
    faculty: Mapped[str] = mapped_column(String(120), nullable=False)

    students: Mapped[List["StudentModel"]] = relationship(
        "StudentModel", back_populates="group", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Group(id={self.id}, name='{self.name}')>"


class StudentModel(Base):
    """Таблица профилей студентов."""

    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    full_name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    group_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("groups.id", ondelete="CASCADE"), nullable=False, index=True
    )
    email: Mapped[Optional[str]] = mapped_column(String(120), unique=True, nullable=True)
    enrollment_year: Mapped[int] = mapped_column(Integer, default=2026, nullable=False)

    group: Mapped["GroupModel"] = relationship("GroupModel", back_populates="students")
    grades: Mapped[List["GradeModel"]] = relationship(
        "GradeModel", back_populates="student", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Student(id={self.id}, name='{self.full_name}')>"


class SubjectModel(Base):
    """Таблица учебных дисциплин."""

    __tablename__ = "subjects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    title: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    teacher_name: Mapped[str] = mapped_column(String(100), nullable=False)
    semester: Mapped[int] = mapped_column(Integer, nullable=False)

    grades: Mapped[List["GradeModel"]] = relationship(
        "GradeModel", back_populates="subject", cascade="all, delete-orphan"
    )

    def __repr__(self) -> str:
        return f"<Subject(id={self.id}, title='{self.title}')>"


class GradeModel(Base):
    """Таблица журнала академической успеваемости."""

    __tablename__ = "grades"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    student_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False, index=True
    )
    subject_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("subjects.id", ondelete="RESTRICT"), nullable=False, index=True
    )
    grade: Mapped[int] = mapped_column(Integer, nullable=False)
    control_type: Mapped[ControlType] = mapped_column(
        Enum(ControlType, native_enum=False), nullable=False
    )
    grade_date: Mapped[date] = mapped_column(Date, nullable=False, default=date.today)

    student: Mapped["StudentModel"] = relationship("StudentModel", back_populates="grades")
    subject: Mapped["SubjectModel"] = relationship("SubjectModel", back_populates="grades")

    __table_args__ = (
        CheckConstraint("grade >= 2 AND grade <= 5", name="ck_grade_range_2_5"),
        UniqueConstraint(
            "student_id", "subject_id", "control_type", "grade_date",
            name="uq_student_subject_control_date"
        ),
    )

    def __repr__(self) -> str:
        return f"<Grade(student_id={self.student_id}, subject_id={self.subject_id}, grade={self.grade})>"

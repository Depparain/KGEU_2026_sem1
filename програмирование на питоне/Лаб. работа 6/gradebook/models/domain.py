"""Доменные сущности (Entities) и объекты передачи данных (DTO)."""

from dataclasses import dataclass
from datetime import date
from enum import Enum
from typing import Optional


class ControlType(str, Enum):
    """Тип академического контроля знаний."""

    LAB = "Лабораторная работа"
    PRACTICE = "Практическая работа"
    TEST = "Контрольное тестирование"
    EXAM = "Экзамен"
    CREDIT = "Дифференцированный зачет"


@dataclass(frozen=True)
class GroupDTO:
    """Академическая группа студентов."""

    id: Optional[int]
    name: str
    faculty: str


@dataclass(frozen=True)
class StudentDTO:
    """Студент института."""

    id: Optional[int]
    full_name: str
    group_id: int
    email: Optional[str] = None
    enrollment_year: int = 2026
    group_name: Optional[str] = None


@dataclass(frozen=True)
class SubjectDTO:
    """Учебная дисциплина."""

    id: Optional[int]
    title: str
    teacher_name: str
    semester: int


@dataclass(frozen=True)
class GradeDTO:
    """Запись об оценке в учебном журнале."""

    id: Optional[int]
    student_id: int
    subject_id: int
    grade: int
    control_type: ControlType
    grade_date: date
    student_name: Optional[str] = None
    subject_title: Optional[str] = None


@dataclass(frozen=True)
class StudentGPA:
    """Сводный показатель успеваемости студента."""

    student_id: int
    full_name: str
    group_name: str
    gpa: float
    total_grades: int


@dataclass(frozen=True)
class SubjectPerformance:
    """Академические метрики по дисциплине."""

    subject_id: int
    subject_title: str
    teacher_name: str
    average_grade: float
    total_records: int
    excellent_count: int  # 5
    good_count: int       # 4
    satisfactory_count: int  # 3
    debt_count: int       # 2

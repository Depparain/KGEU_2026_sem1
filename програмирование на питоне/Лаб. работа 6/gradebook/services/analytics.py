"""Сервисный слой аналитики успеваемости и формирования академических отчетов."""

import logging
from typing import Dict, List, Optional
from gradebook.exceptions import StudentNotFoundError
from gradebook.models.domain import (
    GradeDTO,
    StudentDTO,
    StudentGPA,
    SubjectPerformance,
)
from gradebook.repositories.base import IGradebookRepository

logger = logging.getLogger(__name__)


class GradebookAnalyticsService:
    """Сервис бизнес-логики и аналитической обработки данных журнала."""

    def __init__(self, repository: IGradebookRepository) -> None:
        self.repository = repository

    def get_student_report_card(self, student_id: int) -> Dict:
        """Формирует подробную академическую ведомость студента со всеми оценками и GPA."""
        student = self.repository.get_student_by_id(student_id)
        if not student:
            raise StudentNotFoundError(f"Студент с идентификатором id={student_id} не найден.")

        grades: List[GradeDTO] = self.repository.list_student_grades(student_id)
        gpa_info: Optional[StudentGPA] = self.repository.calculate_student_gpa(student_id)

        # Группировка оценок по дисциплинам
        subjects_map: Dict[str, List[int]] = {}
        for g in grades:
            title = g.subject_title or f"Subject #{g.subject_id}"
            subjects_map.setdefault(title, []).append(g.grade)

        subject_averages = {
            sub: round(sum(marks) / len(marks), 2)
            for sub, marks in subjects_map.items()
        }

        return {
            "student_id": student.id,
            "full_name": student.full_name,
            "group_name": student.group_name,
            "email": student.email,
            "overall_gpa": gpa_info.gpa if gpa_info else 0.0,
            "total_grades_count": len(grades),
            "subject_averages": subject_averages,
            "detailed_grades": grades,
        }

    def get_group_analytics(self, group_name: str) -> Dict:
        """Рассчитывает сводные аналитические показатели успеваемости учебной группы."""
        students = self.repository.list_students_by_group(group_name)
        group_gpa = self.repository.calculate_group_gpa(group_name)

        student_gpas = []
        for s in students:
            if s.id is not None:
                gpa = self.repository.calculate_student_gpa(s.id)
                if gpa:
                    student_gpas.append(gpa)

        # Сортировка по убыванию среднего балла
        student_gpas.sort(key=lambda x: x.gpa, reverse=True)

        return {
            "group_name": group_name,
            "students_count": len(students),
            "group_average_gpa": group_gpa,
            "students_ranking": student_gpas,
        }

    def get_all_subjects_summary(self) -> List[SubjectPerformance]:
        """Возвращает сводные метрики качества обучения по всем зарегистрированным дисциплинам."""
        subjects = self.repository.list_subjects()
        summary = []
        for sub in subjects:
            if sub.id is not None:
                perf = self.repository.get_subject_performance(sub.id)
                summary.append(perf)
        return summary

    def get_academic_debts_report(self) -> List[Dict]:
        """Формирует отчет по академическим задолженностям (студенты с оценкой 2)."""
        debtors: List[StudentDTO] = self.repository.find_debtors()
        report = []
        for student in debtors:
            if student.id is None:
                continue
            all_grades = self.repository.list_student_grades(student.id)
            two_grades = [g for g in all_grades if g.grade == 2]
            report.append({
                "student_id": student.id,
                "full_name": student.full_name,
                "group_name": student.group_name,
                "unresolved_subjects": [g.subject_title for g in two_grades],
                "debts_count": len(two_grades),
            })
        return report

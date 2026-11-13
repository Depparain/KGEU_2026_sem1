"""Модуль первичного наполнения базы данных реалистичными академическими данными."""

import logging
from datetime import date
from typing import Dict, List, Tuple
from gradebook.models.domain import ControlType, GradeDTO
from gradebook.repositories.base import IGradebookRepository

logger = logging.getLogger(__name__)

INITIAL_GROUPS = [
    ("ИИНм-2-26", "Институт цифровых технологий и экономики"),
    ("ИВТм-1-26", "Институт цифровых технологий и экономики"),
]

INITIAL_SUBJECTS = [
    ("Программирование на Python", "Доц. Гаврилов А.Н.", 1),
    ("Базы данных и SQL", "Проф. Ильин Д.В.", 1),
    ("Машинное обучение", "Доц. Ситников П.К.", 1),
    ("Архитектура вычислительных систем", "Ст. преп. Сергеев В.М.", 1),
]

STUDENTS_BY_GROUP = {
    "ИИНм-2-26": [
        ("Орехов К.В.", "orekhov.kv@kgeu.ru"),
        ("Смирнова А.Д.", "smirnova.ad@kgeu.ru"),
        ("Васильев М.С.", "vasiliev.ms@kgeu.ru"),
        ("Кузнецова Е.П.", "kuznetsova.ep@kgeu.ru"),
        ("Новиков Д.А.", "novikov.da@kgeu.ru"),
        ("Морозов А.В.", "morozov.av@kgeu.ru"),
    ],
    "ИВТм-1-26": [
        ("Федоров И.Н.", "fedorov.in@kgeu.ru"),
        ("Попова М.А.", "popova.ma@kgeu.ru"),
        ("Ковалев С.В.", "kovalev.sv@kgeu.ru"),
    ],
}

# (student_index_in_all, subject_index, grade, control_type, date_offset_days)
GRADES_BLUEPRINT: List[Tuple[str, str, int, ControlType, date]] = [
    # Орехов К.В. (высокая успеваемость, отличник)
    ("Орехов К.В.", "Программирование на Python", 5, ControlType.LAB, date(2026, 9, 20)),
    ("Орехов К.В.", "Программирование на Python", 5, ControlType.PRACTICE, date(2026, 10, 15)),
    ("Орехов К.В.", "Программирование на Python", 5, ControlType.EXAM, date(2026, 11, 10)),
    ("Орехов К.В.", "Базы данных и SQL", 5, ControlType.LAB, date(2026, 9, 25)),
    ("Орехов К.В.", "Базы данных и SQL", 5, ControlType.TEST, date(2026, 10, 22)),
    ("Орехов К.В.", "Базы данных и SQL", 5, ControlType.EXAM, date(2026, 11, 12)),
    ("Орехов К.В.", "Машинное обучение", 5, ControlType.LAB, date(2026, 10, 5)),
    ("Орехов К.В.", "Машинное обучение", 4, ControlType.CREDIT, date(2026, 11, 8)),
    ("Орехов К.В.", "Архитектура вычислительных систем", 5, ControlType.EXAM, date(2026, 11, 11)),

    # Смирнова А.Д. (хорошист/отличник)
    ("Смирнова А.Д.", "Программирование на Python", 5, ControlType.LAB, date(2026, 9, 20)),
    ("Смирнова А.Д.", "Программирование на Python", 4, ControlType.EXAM, date(2026, 11, 10)),
    ("Смирнова А.Д.", "Базы данных и SQL", 5, ControlType.LAB, date(2026, 9, 25)),
    ("Смирнова А.Д.", "Базы данных и SQL", 4, ControlType.EXAM, date(2026, 11, 12)),
    ("Смирнова А.Д.", "Машинное обучение", 5, ControlType.CREDIT, date(2026, 11, 8)),

    # Васильев М.С. (стабильный хорошист)
    ("Васильев М.С.", "Программирование на Python", 4, ControlType.LAB, date(2026, 9, 20)),
    ("Васильев М.С.", "Программирование на Python", 4, ControlType.EXAM, date(2026, 11, 10)),
    ("Васильев М.С.", "Базы данных и SQL", 4, ControlType.EXAM, date(2026, 11, 12)),
    ("Васильев М.С.", "Машинное обучение", 3, ControlType.CREDIT, date(2026, 11, 8)),

    # Кузнецова Е.П. (отличница)
    ("Кузнецова Е.П.", "Программирование на Python", 5, ControlType.LAB, date(2026, 9, 20)),
    ("Кузнецова Е.П.", "Программирование на Python", 5, ControlType.EXAM, date(2026, 11, 10)),
    ("Кузнецова Е.П.", "Базы данных и SQL", 5, ControlType.EXAM, date(2026, 11, 12)),
    ("Кузнецова Е.П.", "Машинное обучение", 5, ControlType.CREDIT, date(2026, 11, 8)),

    # Новиков Д.А. (удовлетворительно)
    ("Новиков Д.А.", "Программирование на Python", 3, ControlType.LAB, date(2026, 9, 20)),
    ("Новиков Д.А.", "Программирование на Python", 3, ControlType.EXAM, date(2026, 11, 10)),
    ("Новиков Д.А.", "Базы данных и SQL", 3, ControlType.EXAM, date(2026, 11, 12)),
    ("Новиков Д.А.", "Машинное обучение", 3, ControlType.CREDIT, date(2026, 11, 8)),

    # Морозов А.В. (задолжник: двойка по БД)
    ("Морозов А.В.", "Программирование на Python", 3, ControlType.LAB, date(2026, 9, 20)),
    ("Морозов А.В.", "Базы данных и SQL", 2, ControlType.EXAM, date(2026, 11, 12)),
    ("Морозов А.В.", "Машинное обучение", 3, ControlType.CREDIT, date(2026, 11, 8)),

    # Группа ИВТм-1-26
    ("Федоров И.Н.", "Программирование на Python", 5, ControlType.EXAM, date(2026, 11, 10)),
    ("Федоров И.Н.", "Базы данных и SQL", 4, ControlType.EXAM, date(2026, 11, 12)),
    ("Попова М.А.", "Программирование на Python", 4, ControlType.EXAM, date(2026, 11, 10)),
    ("Попова М.А.", "Базы данных и SQL", 5, ControlType.EXAM, date(2026, 11, 12)),
    ("Ковалев С.В.", "Программирование на Python", 3, ControlType.EXAM, date(2026, 11, 10)),
    ("Ковалев С.В.", "Базы данных и SQL", 2, ControlType.EXAM, date(2026, 11, 12)),
]


def seed_gradebook(repository: IGradebookRepository) -> None:
    """Заполняет репозиторий эталонным набором тестовых данных."""
    logger.info("Начало наполнения базы данных эталонными записями...")

    # 1. Группы
    groups_map: Dict[str, int] = {}
    for name, faculty in INITIAL_GROUPS:
        existing = repository.get_group_by_name(name)
        if existing and existing.id:
            groups_map[name] = existing.id
        else:
            gid = repository.add_group(name, faculty)
            groups_map[name] = gid

    # 2. Дисциплины
    subjects_map: Dict[str, int] = {}
    for title, teacher, sem in INITIAL_SUBJECTS:
        existing = repository.get_subject_by_title(title)
        if existing and existing.id:
            subjects_map[title] = existing.id
        else:
            sid = repository.add_subject(title, teacher, sem)
            subjects_map[title] = sid

    # 3. Студенты
    students_map: Dict[str, int] = {}
    for g_name, stud_list in STUDENTS_BY_GROUP.items():
        gid = groups_map[g_name]
        for full_name, email in stud_list:
            sid = repository.add_student(full_name=full_name, group_id=gid, email=email)
            students_map[full_name] = sid

    # 4. Оценки
    for full_name, sub_title, mark, c_type, g_date in GRADES_BLUEPRINT:
        st_id = students_map[full_name]
        sb_id = subjects_map[sub_title]
        dto = GradeDTO(
            id=None,
            student_id=st_id,
            subject_id=sb_id,
            grade=mark,
            control_type=c_type,
            grade_date=g_date,
        )
        repository.add_grade(dto)

    logger.info(
        "Наполнение успешно завершено: создано групп=%d, дисциплин=%d, студентов=%d, оценок=%d",
        len(groups_map), len(subjects_map), len(students_map), len(GRADES_BLUEPRINT)
    )

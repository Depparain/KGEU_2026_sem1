"""Иерархия доменных исключений системы электронного журнала успеваемости."""


class GradebookError(Exception):
    """Базовое исключение доменной логики журнала успеваемости."""


class EntityNotFoundError(GradebookError):
    """Сущность с указанным идентификатором не найдена в хранилище."""


class StudentNotFoundError(EntityNotFoundError):
    """Студент не найден в базе данных."""


class SubjectNotFoundError(EntityNotFoundError):
    """Дисциплина не найдена в базе данных."""


class GroupNotFoundError(EntityNotFoundError):
    """Учебная группа не найдена в базе данных."""


class DuplicateEntityError(GradebookError):
    """Попытка добавления дублирующей уникальной записи."""


class InvalidGradeValueError(GradebookError):
    """Передана недопустимая академическая оценка (допустимы значения от 2 до 5)."""


class DatabaseTransactionError(GradebookError):
    """Критический сбой при выполнении транзакции в базе данных."""

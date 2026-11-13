"""Низкоуровневый модуль управления подключением и транзакциями SQLite (DB-API 2.0)."""

import contextlib
import logging
import sqlite3
from pathlib import Path
from typing import Generator

logger = logging.getLogger(__name__)

RAW_SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS groups (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    faculty TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    group_id INTEGER NOT NULL,
    email TEXT UNIQUE,
    enrollment_year INTEGER NOT NULL DEFAULT 2026,
    FOREIGN KEY (group_id) REFERENCES groups(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS subjects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL UNIQUE,
    teacher_name TEXT NOT NULL,
    semester INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS grades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    subject_id INTEGER NOT NULL,
    grade INTEGER NOT NULL CHECK (grade >= 2 AND grade <= 5),
    control_type TEXT NOT NULL,
    grade_date TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE,
    FOREIGN KEY (subject_id) REFERENCES subjects(id) ON DELETE RESTRICT,
    UNIQUE (student_id, subject_id, control_type, grade_date)
);

CREATE INDEX IF NOT EXISTS idx_students_group_id ON students(group_id);
CREATE INDEX IF NOT EXISTS idx_grades_student_id ON grades(student_id);
CREATE INDEX IF NOT EXISTS idx_grades_subject_id ON grades(subject_id);
CREATE INDEX IF NOT EXISTS idx_grades_student_subject ON grades(student_id, subject_id);
"""


class SQLiteDatabaseManager:
    """Управление подключениями и жизненным циклом базы данных SQLite."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path

    def get_connection(self) -> sqlite3.Connection:
        """Создает и настраивает оптимизированное соединение с базой данных."""
        conn = sqlite3.connect(
            self.db_path,
            timeout=10.0,
            detect_types=sqlite3.PARSE_DECLTYPES | sqlite3.PARSE_COLNAMES
        )
        conn.row_factory = sqlite3.Row
        # Включение поддержки внешних ключей и режима высокой надежности/производительности WAL
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA journal_mode = WAL;")
        conn.execute("PRAGMA synchronous = NORMAL;")
        return conn

    @contextlib.contextmanager
    def transaction(self) -> Generator[sqlite3.Connection, None, None]:
        """Контекстный менеджер транзакции с автоматическим commit и rollback."""
        conn = self.get_connection()
        try:
            yield conn
            conn.commit()
        except Exception as err:
            conn.rollback()
            logger.error("Транзакция SQLite откачена из-за ошибки: %s", err)
            raise
        finally:
            conn.close()

    def initialize_schema(self) -> None:
        """Инициализирует реляционную структуру таблиц и индексов."""
        with self.transaction() as conn:
            conn.executescript(RAW_SCHEMA_SQL)
        logger.info("Схема SQLite базы данных успешно инициализирована: %s", self.db_path)

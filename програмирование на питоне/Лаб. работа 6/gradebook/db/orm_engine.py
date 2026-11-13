"""Управление подключением и сессиями в SQLAlchemy 2.0."""

import contextlib
import logging
from typing import Generator
from sqlalchemy import Engine, create_engine, event
from sqlalchemy.orm import Session, sessionmaker

from gradebook.config import CONFIG
from gradebook.models.orm import Base

logger = logging.getLogger(__name__)


def create_sqlite_engine(db_url: str = CONFIG.sqlite_orm_url) -> Engine:
    """Создает движок SQLAlchemy с включенной поддержкой внешних ключей в SQLite."""
    engine = create_engine(
        db_url,
        echo=False,
        future=True,
        connect_args={"check_same_thread": False, "timeout": 15}
    )

    # SQLite по умолчанию отключает проверку foreign keys — включаем при каждом коннекте
    @event.listens_for(engine, "connect")
    def set_sqlite_pragma(dbapi_connection, connection_record):
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys = ON;")
        cursor.execute("PRAGMA journal_mode = WAL;")
        cursor.close()

    return engine


class ORMDatabaseManager:
    """Управление фабрикой сессий и схемой базы данных SQLAlchemy."""

    def __init__(self, engine: Engine) -> None:
        self.engine = engine
        self._session_factory = sessionmaker(
            bind=self.engine,
            autoflush=False,
            autocommit=False,
            expire_on_commit=False,
        )

    def initialize_schema(self) -> None:
        """Создает все таблицы, зарегистрированные в Base.metadata."""
        Base.metadata.create_all(bind=self.engine)
        logger.info("Таблицы SQLAlchemy успешно созданы через метаданные.")

    @contextlib.contextmanager
    def session_scope(self) -> Generator[Session, None, None]:
        """Контекстный менеджер транзакционной сессии Unit of Work."""
        session: Session = self._session_factory()
        try:
            yield session
            session.commit()
        except Exception as exc:
            session.rollback()
            logger.error("Сессия SQLAlchemy откачена из-за исключения: %s", exc)
            raise
        finally:
            session.close()

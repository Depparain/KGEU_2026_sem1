"""Конфигурация приложения и управление параметрами окружения."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DatabaseConfig:
    """Параметры подключения к базам данных SQLite."""

    base_dir: Path = Path(__file__).resolve().parent.parent
    sqlite_raw_db_path: Path = base_dir / "gradebook_raw.db"
    sqlite_orm_db_path: Path = base_dir / "gradebook_orm.db"

    @property
    def sqlite_raw_url(self) -> str:
        return f"sqlite:///{self.sqlite_raw_db_path.as_posix()}"

    @property
    def sqlite_orm_url(self) -> str:
        return f"sqlite:///{self.sqlite_orm_db_path.as_posix()}"


CONFIG = DatabaseConfig()

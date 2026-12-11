"""Модели и базовые данные RepairQueue."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("device", "issue", "priority", "status")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"device": "Пример 1", "issue": "Пример 1", "priority": "Пример 1", "status": "Пример 1"},
        {"device": "Пример 2", "issue": "Пример 2", "priority": "Пример 2", "status": "Пример 2"}
    ]

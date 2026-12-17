"""Модели и базовые данные RepairQueue."""

from __future__ import annotations

from datetime import date
from typing import Any


RECORD_FIELDS = ("device", "issue", "priority", "status")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"device": "Пример 1", "issue": "Пример 1", "priority": "Пример 1", "status": "Пример 1"},
        {"device": "Пример 2", "issue": "Пример 2", "priority": "Пример 2", "status": "Пример 2"}
    ]


def _to_date(value: Any) -> date:
    """Преобразовать значение в объект ``date``.

    Поддерживает строку в формате ``YYYY-MM-DD`` (с допустимыми
    короткими форматами ``YYYY/MM/DD`` и ``YYYY.MM.DD``), а также
    ``datetime.date`` и ``datetime.datetime``.

    Raises:
        TypeError: если значение не может быть интерпретировано как дата.
    """
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%Y.%m.%d"):
            try:
                return date.fromisoformat(value.strip().replace("/", "-").replace(".", "-"))
            except ValueError:
                continue
        raise TypeError(f"нельзя распознать дату: {value!r}")
    raise TypeError(f"нельзя распознать дату: {value!r}")

def days_until(value: Any) -> int | None:
    """Сколько дней осталось до указанной даты.

    Отрицательное число означает, что срок уже наступил (просрочено),
    ноль — дата пришла, положительное — дней ещё не истекло.

    Аргумент ``value`` может быть строкой ``YYYY-MM-DD``, объектом
    ``datetime.date`` или ``datetime.datetime``.

    Args:
        value: дата, до которой нужно посчитать дни.

    Returns:
        Количество дней (включительно) от «сегодня» до ``value``.
        ``None``, если ``value`` представляет собой ``None``.

    Raises:
        TypeError: если ``value`` не ``None`` и не распознаётся как дата.
        ValueError: если ``value`` — ``None``.
    """
    if value is None:
        raise ValueError("value не может быть None")

    today = date.today()
    target = _to_date(value)
    return (target - today).days

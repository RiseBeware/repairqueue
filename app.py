"""RepairQueue: Очередь ремонта техники: что сломано, приоритет и статус."""

from __future__ import annotations

VERSION = "0.1.0"


def main() -> None:
    """Точка входа RepairQueue."""
    print(f"RepairQueue {VERSION}")


def _make_item(index: int, *, priority: int, status: str, broken: str) -> dict:
    """Собрать один записной объект заявки на ремонт."""
    return {
        "id": index,
        "device": broken,
        "priority": max(1, min(5, priority)),
        "status": status,
    }

def reset_demo(seed: int = 42) -> list:
    """Вернуть свежий набор демонстрационных данных.

    Возвращает список заявок на ремонт техники с разнообразными
    приоритетами и статусами. Каждая заявка имеет уникальный ``id``,
    описание поломки, приоритет в диапазоне 1..5 и статус.

    Аргумент ``seed`` управляет детерминированностью: при одинаковом
    значении возвращаемый набор будет идентичным.

    Raises:
        TypeError: если ``seed`` не является целым числом.
        ValueError: если ``seed`` отрицательный.

    Returns:
        Список словарей вида ``{"id", "device", "priority", "status"}``.
    """
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise TypeError("seed должен быть целым числом")
    if seed < 0:
        raise ValueError("seed не может быть отрицательным")

    statuses = ("waiting", "in_progress", "done")
    devices = [
        "Ноутбук-бухгалтерия",
        "Дисплей-приёмной",
        "Принтер-учётный",
        "Сканер-архива",
        "Телефон-директора",
        "Сервер-файловый",
    ]

    items: list[dict] = []
    for i in range(1, len(devices) + 1):
        priority = i if i <= 3 else 5 - i
        status = statuses[i % len(statuses)]
        items.append(_make_item(i, priority=priority, status=status, broken=devices[i - 1]))

    return items


if __name__ == "__main__":
    main()

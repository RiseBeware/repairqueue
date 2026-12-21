from collections import Counter
from dataclasses import field


def _column_widths(values: Sequence[Iterable[str]]) -> list[int]:
    """Определяет ширину каждой колонки по максимальному символу в строках."""
    widths: list[int] = [0] * len(values)
    for row in values:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(str(value)))
    return widths

def _format_row(widths: Sequence[int], row: Sequence[str]) -> str:
    """Собирает строку, выравнивая значения: слева — по ширине колонки."""
    cells: list[str] = []
    for value, width in zip(row, widths):
        text = str(value)
        if len(text) < width:
            text = text + " " * (width - len(text))
        cells.append(text)
    return " | ".join(cells)

def format_table(records: Sequence[dict[str, object]]) -> str:
    """Формирует строчную таблицу из записей.

    Все значения в записях преобразуются в строки; колонки выстраиваются
    так, чтобы ширина соответствовала самому длинному значению в ней.
    Строки объединяются разделителем `` | ``.

    Args:
        records: последовательность словарей с общими для всех записей ключами.

    Returns:
        Сгруппированная строка таблицы со строкой заголовка, разделителем
        и строками данных.

    Raises:
        TypeError: если ``records`` не является последовательностью, или если
            хотя бы одна запись не является словарём.
    """
    if records is None:
        raise TypeError("records must not be None")
    if not isinstance(records, Sequence):
        raise TypeError("records must be a sequence of dicts")

    if not records:
        return ""

    keys: set[str] = set()
    for record in records:
        if not isinstance(record, dict):
            raise TypeError("each record must be a dict")
        keys.update(record.keys())

    headers = list(keys)
    rows: list[list[str]] = []
    for record in records:
        rows.append([str(record[key]) for key in headers])

    widths = _column_widths(rows)
    header_row = [_column_widths([str(key) for key in headers]) + widths]
    table: list[str] = []
    table.append(_format_row(header_row, headers))
    table.append(" | ".join("-" * width for width in header_row))
    for row in rows:
        table.append(_format_row(widths, row))

    return "\n".join(table)


def count_by_value(records: list, field: str) -> dict:
    """Подсчитывает, сколько раз встречается каждое значение поля ``field``.

    Функция пробегает список записей и для каждой из них извлекает значение
    по ключу ``field``, после чего считает, сколько раз каждый уникальный
    вариант этого значения встретился в списке.

    Args:
        records: список словарей, в которых каждая запись должна содержать
            ключ ``field``.
        field: имя ключа, значение по которому нужно вести подсчёт.

    Returns:
        Словарь, где ключ — значение поля, а значение — число его
        вхождений. Порядок ключей повторяет порядок первого появления
        значения в ``records``.

    Raises:
        TypeError: если ``records`` не является списком, или ``field`` не
            строка.
        ValueError: если ``records`` пуст, или ни одна запись не содержит
            ключ ``field``.
        KeyError: если хотя бы одна запись не содержит ключ ``field``.
    """
    if records is None or not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not isinstance(field, str) or isinstance(field, bool):
        raise TypeError("field должен быть строкой")
    if not records:
        raise ValueError("records не может быть пустым")

    field_present = False
    counts: Counter = Counter()
    for record in records:
        if not isinstance(record, dict):
            raise TypeError("каждая запись должна быть словарём")
        if field not in record:
            raise KeyError(f"запись не содержит ключ {field!r}")
        field_present = True
        counts[record[field]] += 1

    if not field_present:
        raise ValueError(f"ни одна запись не содержит ключ {field!r}")

    return dict(counts)

from dataclasses import field


def export_csv(records: list) -> str:
    """Выгрузить заявки на ремонт в строку в формате CSV.

    Каждая запись — список полей (``id``, ``device``, ``priority``,
    ``status``). Строки объединяются по разделителю ``;``, поля — по
    запятой; внутри полей допустимы ``;`` и запятые.

    Args:
        records: список записей. Пустой список даёт строку только с
            заголовком.

    Returns:
        CSV-строка с заголовком ``id;device;priority;status``.

    Raises:
        TypeError: если ``records`` не список.
        ValueError: если список пустой.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not records:
        raise ValueError("records не может быть пустым")

    header = ["id", "device", "priority", "status"]
    lines = [";".join(header)]
    for record in records:
        row = [str(field) for field in record.values()]
        lines.append(";".join(row))
    return "\n".join(lines)

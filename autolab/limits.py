"""Перевірка лімітів одного запуску студентського коду (вимога NFR-03)."""

MEMORY_LIMIT_MB = 512
TIME_LIMIT_S = 10.0
PROCESS_LIMIT = 64
TIME_TOLERANCE_S = 0.05  # точність вимірювання часу

OK = "OK"
LIMIT_EXCEEDED = "LIMIT_EXCEEDED"


def verdict(memory_mb: float, time_s: float, processes: int) -> str:
    """Повертає вердикт запуску за спожитими ресурсами.

    Межі включні: рівно 512 МБ, 10 с і 64 процеси ще дозволені.
    """
    if memory_mb < 0 or time_s < 0 or processes < 1:
        raise ValueError("некоректні виміри ресурсів")
    if memory_mb > MEMORY_LIMIT_MB:
        return LIMIT_EXCEEDED
    if time_s > TIME_LIMIT_S + TIME_TOLERANCE_S:
        return LIMIT_EXCEEDED
    if processes > PROCESS_LIMIT:
        return LIMIT_EXCEEDED
    return OK

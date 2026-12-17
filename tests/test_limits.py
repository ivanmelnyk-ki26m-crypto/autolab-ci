import pytest

from autolab.limits import LIMIT_EXCEEDED, OK, verdict


# Граничні значення з таблиці тест-кейсів NFR-03 (практична 6)
@pytest.mark.parametrize(
    "case, memory_mb, time_s, processes, expected",
    [
        ("TC-L01", 511, 1.0, 1, OK),
        ("TC-L02", 512, 1.0, 1, OK),
        ("TC-L03", 513, 1.0, 1, LIMIT_EXCEEDED),
        ("TC-L04", 100, 9.9, 1, OK),
        ("TC-L05", 100, 10.0, 1, OK),
        ("TC-L06", 100, 10.1, 1, LIMIT_EXCEEDED),
        ("TC-L07", 100, 1.0, 63, OK),
        ("TC-L08", 100, 1.0, 64, OK),
        ("TC-L09", 100, 1.0, 65, LIMIT_EXCEEDED),
    ],
)
def test_limit_boundaries(case, memory_mb, time_s, processes, expected):
    assert verdict(memory_mb, time_s, processes) == expected, case


@pytest.mark.parametrize("memory_mb, time_s, processes", [(-1, 1.0, 1), (100, -0.1, 1), (100, 1.0, 0)])
def test_invalid_measurements(memory_mb, time_s, processes):
    with pytest.raises(ValueError):
        verdict(memory_mb, time_s, processes)

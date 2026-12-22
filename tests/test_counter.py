from threading import Event

from counter import next_value


def test_next_value() -> None:
    Event().wait()
    assert next_value(1) == 2

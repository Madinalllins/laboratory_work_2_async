"""Вспомогательные функции для замера времени.

    with print_time():      # печатает общее время блока
        main()

    log("alice: ответ")     # печатает строку с меткой времени от старта:
                            # [ 0.5s] alice: ответ
"""

from contextlib import contextmanager
from time import monotonic

# Начальная отметка монотонного таймера. Перевод системных часов ей не мешает.
_start = monotonic()


def log(message: str) -> None:
    # Показываем секунды от старта с одним знаком после запятой.
    print(f"[{monotonic() - _start:5.1f}s] {message}")


# Позволяет использовать print_time() в конструкции with.
@contextmanager
def print_time():
    # Обновляем общую точку отсчёта для log и print_time.
    global _start
    _start = monotonic()
    # Здесь выполняется блок with. После него печатаем общее время.
    yield
    print(f"Time elapsed: {monotonic() - _start:.2f}s")

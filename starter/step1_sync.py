"""Шаг 1. Синхронная программа.

Задание: реализуйте функцию work(n), которая
  1. печатает "start n"
  2. ждёт 1 секунду (time.sleep)
  3. печатает "done n"

и функцию main(), которая вызывает work для n от 1 до 10.
Запустите с замером времени. Сколько секунд заняла программа?
"""

import time

from timer import print_time


def work(n: int) -> None:
    print(f"start {n}")
    # Поток занят ожиданием. До done следующая работа не начнётся.
    time.sleep(1)
    print(f"done {n}")


def main() -> None:
    # Номера от 1 до 10. Десять пауз по секунде дают около 10 с.
    for n in range(1, 11):
        work(n)


if __name__ == "__main__":
    # Замеряем время всего цикла, включая паузы.
    with print_time():
        main()

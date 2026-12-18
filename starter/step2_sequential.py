"""Шаг 2а: async и await с последовательным ожиданием."""

import asyncio

from timer import print_time


async def work(n: int) -> None:
    print(f"start {n}")
    # На время паузы корутина уступает управление циклу событий.
    await asyncio.sleep(1)
    print(f"done {n}")


async def main() -> None:
    # Здесь одновременно ждёт только одна задача, поэтому снова около 10 с.
    for n in range(1, 11):
        # Следующая итерация начнётся только после завершения work.
        await work(n)


if __name__ == "__main__":
    with print_time():
        # Запускаем цикл событий и выполняем main до конца.
        asyncio.run(main())

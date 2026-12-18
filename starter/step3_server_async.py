"""Асинхронная версия сервера из шага 3."""

import asyncio

from timer import log, print_time

# В каждой паре указаны имя клиента и время ожидания базы в секундах.
CLIENTS = [
    ("alice", 0.5),
    ("bob", 5.0),
    ("carol", 0.5),
    ("dave", 0.5),
    ("eve", 0.5),
]


async def handle_request(client: str, duration: float) -> None:
    log(f"{client}: запрос принят")
    # Пока bob ждёт 5 с, carol успевает получить ответ за 0,5 с.
    await asyncio.sleep(duration)
    log(f"{client}: ответ отправлен")


async def main() -> None:
    # Запускаем обработчики вместе. Общее время задаёт самый долгий запрос (5 с).
    await asyncio.gather(
        # Звёздочка передаёт в gather отдельную корутину для каждого клиента.
        *(handle_request(client, duration) for client, duration in CLIENTS)
    )


if __name__ == "__main__":
    with print_time():
        asyncio.run(main())

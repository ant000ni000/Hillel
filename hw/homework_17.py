import asyncio
import random

async def producer(queue):
    for i in range(1, 11):
        await asyncio.sleep(1)
        task = f"Task {i}"
        await queue.put(task)
        print(f"The task is added: {task}")
    for i in range(3):
        await queue.put(None)


async def consumer(queue):
    while True:
        task = await queue.get()
        if task is None:
            break
        print(f"The task is in process: {task}")
        await asyncio.sleep(random.randint(2, 3))
        print(f"The task is done: {task}")

async def main():
    queue = asyncio.Queue(maxsize=5)
    await asyncio.gather(
        producer(queue),
        consumer(queue),
        consumer(queue),
        consumer(queue))

asyncio.run(main())

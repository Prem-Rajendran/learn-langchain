import asyncio


async def do_stuff(duration: int, id: int):
    print(f"Doing stuff - {id}")
    if id == 2:
        raise ValueError("Something went wrong")
    await asyncio.sleep(duration)
    print(f"Completed stuff - {id}")


async def main():
    task1 = asyncio.create_task(do_stuff(2, 1))
    task2 = asyncio.create_task(do_stuff(2, 2))
    task3 = asyncio.create_task(do_stuff(2, 3))
    results = await asyncio.gather(task1, task2, task3)


if __name__ == "__main__":
    asyncio.run(main())

import asyncio

async def do_stuff(duration:int, id:int):
    print(f"Doing stuff - {id}")
    if id == 2:
        raise ValueError("Something went wrong")
    await asyncio.sleep(duration)
    print(f"Completed stuff - {id}")

async def main():
    tasks: list[asyncio.Task[bytes]] = []
    async with asyncio.TaskGroup() as tg:
        for i, sleep_time in enumerate([2, 1, 3], start=1):
            task = tg.create_task(do_stuff(sleep_time, i))
            tasks.append(task)

    results = []
    for task in tasks:
        if task.cancelled() or task.exception():
            print(f"Task Gracefully failed {task.get_name()}")
        else:
            results.append(task.result())

    for result in results:
        print(f"Received results: {result}")
        

if __name__ == "__main__":
    asyncio.run(main())
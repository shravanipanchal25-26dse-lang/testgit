import asyncio

async def t1():
    print("Task 1 started")
    await asyncio.sleep(5)
    print("Task 1 finished")

async def t2():
    print("Task 2 started")
    await asyncio.sleep(1)
    print("Task 2 finished")

async def main():
    await asyncio.gather(t1(),t2())

asyncio.run(main())
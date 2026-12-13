import asyncio


async def compute_value():
    print('Co-routine started for compute_value')
    await asyncio.sleep(10)
    print('Co-routine completed for compute_value')

async def another_function():
    print('Co-routine started for another function')
    await compute_value()
    print('Co-routine completed for another function')

async def main():
    await another_function()

if __name__ == '__main__':
    asyncio.run(main())

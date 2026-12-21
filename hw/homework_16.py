import asyncio
import aiohttp

async def fetch_content(url: str):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                await resp.text()
                return resp.status

    except aiohttp.ClientError as error:
        return f"Error: {error}"
    except asyncio.TimeoutError:
        return "Error: time out"


async def fetch_all(urls: list):
    tasks = []
    for url in urls:
        tasks.append(fetch_content(url))
    results = await asyncio.gather(*tasks)

    for i in range(len(urls)):
        url = urls[i]
        status = results[i]
        print(f"URL: {url}, Status: {status}")


asyncio.run(fetch_all([
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/wrong/",
    "https://httpbin.org/delay/1",
    "https://hard.rozetka.com.ua/ua/videocards/c80087/"]))
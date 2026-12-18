import asyncio
import random


async def download_page(url: str):
    download_time = random.randint(1, 5)
    await asyncio.sleep(download_time)
    print(f"Page {url} is launched in {download_time} seconds")


async def main(urls: list):
    tasks = []
    for url in urls:
        tasks.append(download_page(url))
    await asyncio.gather(*tasks)


if __name__ == "__main__":
    urls = [
    "https://www.youtube.com",
    "https://wikipedia.org",
    "https://www.google.com",
    "https://www.djangoproject.com",
    "https://www.codewars.com/"]
    asyncio.run(main(urls))
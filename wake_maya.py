"""Open Maya in a real headless browser and click the wake-up button if the app is asleep.

A plain HTTP request does not wake a Streamlit Community Cloud app: it only returns
the static sleep page. A browser visit (and a button click when asleep) does.
"""
import asyncio
import sys

from playwright.async_api import async_playwright

URLS = [
    "https://fatumaimktg.streamlit.app/",
]

WAKE_BUTTON = "Yes, get this app back up!"


async def wake(page, url: str) -> bool:
    await page.goto(url, wait_until="domcontentloaded", timeout=120_000)
    await page.wait_for_timeout(8_000)

    button = page.get_by_role("button", name=WAKE_BUTTON)
    if await button.count() > 0:
        print(f"ASLEEP  {url} -> clicking wake-up button")
        await button.first.click()
        # Give the app time to boot ("Your app is in the oven")
        await page.wait_for_timeout(90_000)
        still_asleep = await page.get_by_role("button", name=WAKE_BUTTON).count() > 0
        if still_asleep:
            print(f"FAILED  {url} is still asleep")
            return False
        print(f"WOKE    {url}")
    else:
        # Stay a little so the visit counts as traffic
        await page.wait_for_timeout(20_000)
        print(f"AWAKE   {url}")
    return True


async def main() -> int:
    ok = True
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        for url in URLS:
            try:
                ok = await wake(page, url) and ok
            except Exception as exc:  # noqa: BLE001
                print(f"ERROR   {url}: {exc}")
                ok = False
        await browser.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))

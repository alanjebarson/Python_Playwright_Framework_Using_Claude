"""
helpers.py — equivalent of utils/helpers.ts
"""
import os
import time
from datetime import date
from playwright.sync_api import Page


def wait_for_network_idle(page: Page, timeout: int = 5000) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=timeout)
    except Exception:
        pass


def retry_click(page: Page, selector: str, retries: int = 3) -> None:
    for attempt in range(retries):
        try:
            page.click(selector, timeout=5000)
            return
        except Exception:
            if attempt == retries - 1:
                raise RuntimeError(
                    f'Failed to click "{selector}" after {retries} retries'
                )


def ensure_dir(dir_path: str) -> None:
    os.makedirs(dir_path, exist_ok=True)


def get_date_folder() -> str:
    return str(date.today())


def screenshot_path(name: str) -> str:
    folder = os.path.join("screenshots", get_date_folder())
    ensure_dir(folder)
    return os.path.join(folder, f"{name}-{int(time.time() * 1000)}.png")


def dismiss_cookie_banner(page: Page) -> None:
    selectors = [
        'button:has-text("Accept")',
        'button:has-text("Accept All")',
        'button:has-text("I Agree")',
        '[id*="cookie"] button',
        '[class*="cookie"] button',
    ]
    for selector in selectors:
        el = page.locator(selector).first
        try:
            if el.is_visible(timeout=1000):
                el.click(timeout=2000)
                break
        except Exception:
            pass

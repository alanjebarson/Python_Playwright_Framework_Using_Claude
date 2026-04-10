"""
BasePage — Shared methods inherited by all page objects.
Enhanced with reusable methods for BankBazaar QA automation.
"""
import os
import time
from datetime import date
from typing import Optional
from playwright.sync_api import Page, Locator, expect, TimeoutError as PlaywrightTimeoutError


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.default_timeout = 15000

    # ─────────────────────────────────────────────
    # LOCATOR
    # ─────────────────────────────────────────────

    def get_locator(self, locator_type: str, locator_value: str) -> Locator:
        strategies = {
            "xpath":             f"xpath={locator_value}",
            "id":                f"#{locator_value}",
            "name":              f"[name='{locator_value}']",
            "tag_name":          locator_value,
            "class":             f".{locator_value}",
            "css":               locator_value,
            "link_text":         f"text={locator_value}",
            "partial_link_text": f"text={locator_value}",
            "placeholder":       f"[placeholder='{locator_value}']",
            "data_testid":       f"[data-testid='{locator_value}']",
            "aria_label":        f"[aria-label='{locator_value}']",
            "role":              f"role={locator_value}",
        }
        if locator_type not in strategies:
            raise Exception(
                f"Invalid locator type: '{locator_type}'. "
                f"Valid types: {list(strategies.keys())}"
            )
        return self.page.locator(strategies[locator_type])

    # ─────────────────────────────────────────────
    # NAVIGATION
    # ─────────────────────────────────────────────

    def navigate(self, url: str = "/") -> None:
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def reload_page(self) -> None:
        self.page.reload()
        self.page.wait_for_load_state("domcontentloaded")

    def go_back(self) -> None:
        self.page.go_back()
        self.page.wait_for_load_state("domcontentloaded")

    def go_forward(self) -> None:
        self.page.go_forward()
        self.page.wait_for_load_state("domcontentloaded")

    def get_current_url(self) -> str:
        return self.page.url

    def get_title(self) -> str:
        return self.page.title()

    def wait_for_url_contains(self, partial_url: str, timeout: int = 15000) -> None:
        self.page.wait_for_url(f"**{partial_url}**", timeout=timeout)

    def wait_for_url_exact(self, url: str, timeout: int = 15000) -> None:
        self.page.wait_for_url(url, timeout=timeout)

    # ─────────────────────────────────────────────
    # WAIT
    # ─────────────────────────────────────────────

    def wait_for_page_load(self) -> None:
        try:
            self.page.wait_for_load_state("networkidle", timeout=self.default_timeout)
        except Exception:
            pass

    def wait_for_element_visible(self, locator_type: str, locator_value: str, timeout: int = 15000) -> None:
        self.get_locator(locator_type, locator_value).wait_for(state="visible", timeout=timeout)

    def wait_for_element_hidden(self, locator_type: str, locator_value: str, timeout: int = 15000) -> None:
        self.get_locator(locator_type, locator_value).wait_for(state="hidden", timeout=timeout)

    def wait_for_element_enabled(self, locator_type: str, locator_value: str, timeout: int = 15000) -> None:
        self.get_locator(locator_type, locator_value).wait_for(state="attached", timeout=timeout)

    def wait_seconds(self, seconds: float) -> None:
        time.sleep(seconds)

    def wait_for_text_visible(self, text: str, timeout: int = 15000) -> None:
        self.page.get_by_text(text).wait_for(state="visible", timeout=timeout)

    # ─────────────────────────────────────────────
    # CLICK
    # ─────────────────────────────────────────────

    def click(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).click()

    def click_by_js(self, locator_type: str, locator_value: str) -> None:
        locator = self.get_locator(locator_type, locator_value)
        self.page.evaluate("el => el.click()", locator)

    def double_click(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).dbl_click()

    def right_click(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).click(button="right")

    def click_if_visible(self, locator_type: str, locator_value: str) -> bool:
        el = self.get_locator(locator_type, locator_value).first
        try:
            if el.is_visible(timeout=3000):
                el.click()
                return True
        except Exception:
            pass
        return False

    def click_by_text(self, text: str) -> None:
        self.page.get_by_text(text).click()

    def click_by_role(self, role: str, name: str) -> None:
        self.page.get_by_role(role, name=name).click()

    # ─────────────────────────────────────────────
    # INPUT
    # ─────────────────────────────────────────────

    def enter_text(self, locator_type: str, locator_value: str, text: str) -> None:
        self.get_locator(locator_type, locator_value).fill(text)

    def enter_text_by_js(self, locator_type: str, locator_value: str, text: str) -> None:
        locator = self.get_locator(locator_type, locator_value)
        self.page.evaluate("(el, val) => el.value = val", locator, text)

    def clear_and_type(self, locator_type: str, locator_value: str, text: str) -> None:
        el = self.get_locator(locator_type, locator_value)
        el.clear()
        el.fill(text)

    def press_key(self, locator_type: str, locator_value: str, key: str) -> None:
        self.get_locator(locator_type, locator_value).press(key)

    def press_enter(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).press("Enter")

    def select_dropdown(self, locator_type: str, locator_value: str, option: str) -> None:
        self.get_locator(locator_type, locator_value).select_option(option)

    def select_dropdown_by_index(self, locator_type: str, locator_value: str, index: int) -> None:
        self.get_locator(locator_type, locator_value).select_option(index=index)

    def check_checkbox(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).check()

    def uncheck_checkbox(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).uncheck()

    def upload_file(self, locator_type: str, locator_value: str, file_path: str) -> None:
        self.get_locator(locator_type, locator_value).set_input_files(file_path)

    # ─────────────────────────────────────────────
    # TEXT & VALUE
    # ─────────────────────────────────────────────

    def get_text(self, locator_type: str, locator_value: str) -> str:
        text = self.get_locator(locator_type, locator_value).inner_text()
        print(f"Text: {text}")
        return text

    def get_input_value(self, locator_type: str, locator_value: str) -> str:
        return self.get_locator(locator_type, locator_value).input_value()

    def get_attribute(self, locator_type: str, locator_value: str, attribute: str) -> Optional[str]:
        return self.get_locator(locator_type, locator_value).get_attribute(attribute)

    def get_all_texts(self, locator_type: str, locator_value: str) -> list:
        return self.get_locator(locator_type, locator_value).all_inner_texts()

    def get_element_count(self, locator_type: str, locator_value: str) -> int:
        return self.get_locator(locator_type, locator_value).count()

    # ─────────────────────────────────────────────
    # SCROLL
    # ─────────────────────────────────────────────

    def scroll_to_element(self, locator: Locator) -> None:
        locator.scroll_into_view_if_needed()

    def scroll_to_top(self) -> None:
        self.page.evaluate("window.scrollTo(0, 0)")

    def scroll_to_bottom(self) -> None:
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def scroll_by(self, x: int = 0, y: int = 500) -> None:
        self.page.evaluate(f"window.scrollBy({x}, {y})")

    # ─────────────────────────────────────────────
    # POPUP & ALERT
    # ─────────────────────────────────────────────

    def close_popups_if_visible(self) -> None:
        close_selectors = [
            '[class*="close"]',
            '[aria-label*="close" i]',
            '[aria-label*="dismiss" i]',
            'button:has-text("Close")',
            'button:has-text("No thanks")',
            'button:has-text("Maybe later")',
            'button:has-text("Skip")',
            'button:has-text("Cancel")',
            '[class*="modal"] [class*="close"]',
        ]
        for selector in close_selectors:
            el = self.page.locator(selector).first
            try:
                if el.is_visible(timeout=1000):
                    el.click(timeout=2000)
                    print(f"Closed popup: {selector}")
            except Exception:
                pass

    def accept_alert(self) -> None:
        self.page.on("dialog", lambda dialog: dialog.accept())

    def dismiss_alert(self) -> None:
        self.page.on("dialog", lambda dialog: dialog.dismiss())

    def get_alert_text(self) -> str:
        text = []
        self.page.on("dialog", lambda dialog: text.append(dialog.message))
        return text[0] if text else ""

    # ─────────────────────────────────────────────
    # FRAME & TAB
    # ─────────────────────────────────────────────

    def switch_to_frame(self, frame_locator: str) -> Page:
        return self.page.frame_locator(frame_locator)

    def switch_to_new_tab(self) -> Page:
        with self.page.context.expect_page() as new_page:
            pass
        return new_page.value

    def close_current_tab(self) -> None:
        self.page.close()

    def get_all_tabs(self) -> list:
        return self.page.context.pages

    # ─────────────────────────────────────────────
    # SCREENSHOT
    # ─────────────────────────────────────────────

    def take_screenshot(self, name: str) -> str:
        folder = os.path.join("screenshots", str(date.today()))
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"{name}-{int(time.time() * 1000)}.png")
        self.page.screenshot(path=path, full_page=True)
        print(f"Screenshot saved: {path}")
        return path

    def take_element_screenshot(self, locator_type: str, locator_value: str, name: str) -> str:
        folder = os.path.join("screenshots", str(date.today()))
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"{name}-{int(time.time() * 1000)}.png")
        self.get_locator(locator_type, locator_value).screenshot(path=path)
        print(f"Element screenshot saved: {path}")
        return path

    # ─────────────────────────────────────────────
    # VISIBILITY & STATE
    # ─────────────────────────────────────────────

    def is_element_visible(self, locator_type: str, locator_value: str) -> bool:
        try:
            return self.get_locator(locator_type, locator_value).is_visible()
        except Exception:
            return False

    def is_element_not_visible(self, locator_type: str, locator_value: str) -> bool:
        return not self.is_element_visible(locator_type, locator_value)

    def is_element_enabled(self, locator_type: str, locator_value: str) -> bool:
        return self.get_locator(locator_type, locator_value).is_enabled()

    def is_element_disabled(self, locator_type: str, locator_value: str) -> bool:
        return self.get_locator(locator_type, locator_value).is_disabled()

    def is_checkbox_checked(self, locator_type: str, locator_value: str) -> bool:
        return self.get_locator(locator_type, locator_value).is_checked()

    def is_text_present(self, text: str) -> bool:
        return self.page.get_by_text(text).is_visible()

    # ─────────────────────────────────────────────
    # NETWORK & API
    # ─────────────────────────────────────────────

    def get_network_response(self, url_contains: str) -> dict:
        response_data = {}
        def handle_response(response):
            if url_contains in response.url:
                try:
                    response_data["url"]    = response.url
                    response_data["status"] = response.status
                    response_data["body"]   = response.json()
                except Exception:
                    pass
        self.page.on("response", handle_response)
        return response_data

    def verify_campaign_id_in_network(self, campaign_id: str) -> bool:
        found = []
        def handle_request(request):
            if campaign_id in request.url or campaign_id in str(request.post_data):
                found.append(True)
        self.page.on("request", handle_request)
        return len(found) > 0

    # ─────────────────────────────────────────────
    # ASSERTIONS
    # ─────────────────────────────────────────────

    def assert_condition(self, condition: bool, success_msg: str, failure_msg: str) -> None:
        assert condition, f"FAILED :: {failure_msg}"
        print(f"PASSED :: {success_msg}")

    def assert_text_equals(self, locator_type: str, locator_value: str, expected: str) -> None:
        actual = self.get_text(locator_type, locator_value)
        assert actual == expected, f"FAILED :: Expected '{expected}' but got '{actual}'"
        print(f"PASSED :: Text matches: {expected}")

    def assert_text_contains(self, locator_type: str, locator_value: str, expected: str) -> None:
        actual = self.get_text(locator_type, locator_value)
        assert expected in actual, f"FAILED :: '{expected}' not found in '{actual}'"
        print(f"PASSED :: Text contains: {expected}")

    def assert_url_contains(self, partial_url: str) -> None:
        current = self.get_current_url()
        assert partial_url in current, f"FAILED :: Expected URL to contain '{partial_url}' but got '{current}'"
        print(f"PASSED :: URL contains: {partial_url}")

    def assert_url_exact(self, url: str) -> None:
        current = self.get_current_url()
        assert current == url, f"FAILED :: Expected '{url}' but got '{current}'"
        print(f"PASSED :: URL matches: {url}")

    def assert_element_visible(self, locator_type: str, locator_value: str, msg: str = "") -> None:
        visible = self.is_element_visible(locator_type, locator_value)
        assert visible, f"FAILED :: Element not visible. {msg}"
        print(f"PASSED :: Element visible: {locator_value}")

    def assert_element_not_visible(self, locator_type: str, locator_value: str, msg: str = "") -> None:
        visible = self.is_element_visible(locator_type, locator_value)
        assert not visible, f"FAILED :: Element should not be visible. {msg}"
        print(f"PASSED :: Element not visible: {locator_value}")

    def assert_element_enabled(self, locator_type: str, locator_value: str) -> None:
        enabled = self.is_element_enabled(locator_type, locator_value)
        assert enabled, f"FAILED :: Element not enabled: {locator_value}"
        print(f"PASSED :: Element enabled: {locator_value}")

    def assert_title_contains(self, expected: str) -> None:
        title = self.get_title()
        assert expected in title, f"FAILED :: Expected title to contain '{expected}' but got '{title}'"
        print(f"PASSED :: Title contains: {expected}")

    def assert_attribute_equals(self, locator_type: str, locator_value: str, attribute: str, expected: str) -> None:
        actual = self.get_attribute(locator_type, locator_value, attribute)
        assert actual == expected, f"FAILED :: Expected attribute '{attribute}' = '{expected}' but got '{actual}'"
        print(f"PASSED :: Attribute {attribute} = {expected}")

    def assert_count(self, locator_type: str, locator_value: str, expected_count: int) -> None:
        actual = self.get_element_count(locator_type, locator_value)
        assert actual == expected_count, f"FAILED :: Expected {expected_count} elements but found {actual}"
        print(f"PASSED :: Element count = {expected_count}")

    # ─────────────────────────────────────────────
    # JAVASCRIPT
    # ─────────────────────────────────────────────

    def execute_script(self, script: str) -> any:
        return self.page.evaluate(script)

    def get_local_storage(self, key: str) -> Optional[str]:
        return self.page.evaluate(f"localStorage.getItem('{key}')")

    def set_local_storage(self, key: str, value: str) -> None:
        self.page.evaluate(f"localStorage.setItem('{key}', '{value}')")

    def get_cookie(self, name: str) -> Optional[dict]:
        cookies = self.page.context.cookies()
        return next((c for c in cookies if c["name"] == name), None)

    def clear_cookies(self) -> None:
        self.page.context.clear_cookies()

    # ─────────────────────────────────────────────
    # HOVER & DRAG
    # ─────────────────────────────────────────────

    def hover(self, locator_type: str, locator_value: str) -> None:
        self.get_locator(locator_type, locator_value).hover()

    def drag_and_drop(self, source_type: str, source_value: str,
                      target_type: str, target_value: str) -> None:
        source = self.get_locator(source_type, source_value)
        target = self.get_locator(target_type, target_value)
        source.drag_to(target)

    # ─────────────────────────────────────────────
    # PRINT HELPERS
    # ─────────────────────────────────────────────

    def log(self, message: str) -> None:
        print(f"[LOG] {message}")

    def log_step(self, step_number: int, description: str) -> None:
        print(f"\n[STEP {step_number}] {description}")

    def log_pass(self, message: str) -> None:
        print(f"[PASS] {message}")

    def log_fail(self, message: str) -> None:
        print(f"[FAIL] {message}")
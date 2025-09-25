```python
from playwright.sync_api import Page, expect


class _LOCATORS:
    HOME_PAGE_TITLE = "//span[contains(text(), 'Home page')]"  # Using XPath for robustness


class HomePage:
    def __init__(self, page: Page):
        self.page = page
        self.locators = _LOCATORS()

    def goto(self):
        self.page.goto("https://magento.softwaretestingboard.com/")

    def wait_for_home_page_to_load(self):
        expect(self.page.locator(self.locators.HOME_PAGE_TITLE)).to_be_visible()


```


```
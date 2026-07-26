import re
from pages.base_page import BasePage


class HomePage(BasePage):
    URL = "https://www.vidio.com/"
    HEADER = "header"

    def load(self):
        self.navigate(self.URL)

    def verify_page_elements(self):
        self.wait_for_element(self.HEADER)

    def get_page_title(self) -> str:
        return self.page.title()

    def get_search_box(self):
        return self.page.get_by_role("textbox", name="What to watch today?")

    def search_keyword(self, keyword: str):
        search_box = self.get_search_box()
        search_box.wait_for(state="visible")
        search_box.click()
        search_box.fill(keyword)
        search_box.press("Enter")

    def get_search_results(self):
        """Locator untuk item hasil pencarian di halaman /search."""
        return self.page.locator("a[href*='/search']").or_(
            self.page.get_by_role("link", name=re.compile(r".+"))
        )

    def is_on_search_results_page(self) -> bool:
        # Vidio biasanya redirect ke /search?q=<keyword> setelah submit
        try:
            self.page.wait_for_url(re.compile(r".*search.*"), timeout=8000)
            return True
        except Exception:
            return False

    def navigate_to_category(self, category_name: str):
        """Klik link kategori di navbar/menu berdasarkan nama (mis. 'Live TV', 'Series')."""
        category_link = self.page.get_by_role("link", name=re.compile(category_name, re.IGNORECASE))
        category_link.first.wait_for(state="visible")
        category_link.first.click()

    def is_mobile_version_loaded(self) -> bool:
        """Vidio redirect ke domain m.vidio.com saat diakses dari viewport mobile."""
        return "m.vidio.com" in self.page.url

    def is_login_button_visible(self) -> bool:
        login_button = self.page.get_by_test_id("Sign In")
        try:
            login_button.first.wait_for(state="visible", timeout=5000)
            return True
        except Exception:
            return False

    def get_link_count(self) -> int:
        return self.page.locator("a").count()
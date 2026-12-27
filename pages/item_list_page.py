from pytest_playwright.pytest_playwright import page


class ItemListPage:
    def __init__(self, page: page):
        self.page = page

    def search(self, item):
        self.page.get_by_label("備品をさがす ").fill(item)
        self.page.get_by_role("button", name="検索").click()

    def open_borrow(self, item):
        self.page.get_by_role("row", name=item).get_by_role("link").click()

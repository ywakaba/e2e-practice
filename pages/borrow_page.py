from pytest_playwright.pytest_playwright import page


class BorrowPage:
    def __init__(self, page: page):
        self.page = page

    def borrow(self, due, purpose):
        self.page.get_by_role("textbox", name="返す日").fill(due.isoformat())
        self.page.get_by_role("textbox", name="使う目的").fill(purpose)
        self.page.get_by_role("button", name="貸し出しを登録").click()

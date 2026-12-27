from pytest_playwright.pytest_playwright import page


class LoginPage:
    def __init__(self, page: page):
        self.page = page

    def login(self, user, password):
        self.page.get_by_label("ユーザー名").fill(user)
        self.page.get_by_label("パスワード").fill(password)
        self.page.get_by_role("button", name="ログイン").click()

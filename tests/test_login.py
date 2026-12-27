from playwright.sync_api import Page, expect


def test_login(page: Page):
    page.goto("/login")
    page.get_by_label("ユーザー名").fill("tanaka")
    page.get_by_label("パスワード").fill("renshu-1234")
    page.get_by_role("button", name="ログイン").click()
    expect(page.get_by_role("heading", name="備品の一覧")).to_be_visible()


def test_login_wrong_password(page: Page):
    page.goto("/login")
    page.get_by_label("ユーザー名").fill("tanaka")
    page.get_by_label("パスワード").fill("wrong")
    page.get_by_role("button", name="ログイン").click()
    # role="alert" の要素を取得して表示・文言を検証
    alert = page.get_by_role("alert")
    expect(alert).to_be_visible()
    expect(alert).to_contain_text("ユーザー名かパスワードが違います")


def test_login_suzuki(logged_in_suzuki: Page):
    # page.goto("/login")
    # page.get_by_label("ユーザー名").fill("tanaka")
    # page.get_by_label("パスワード").fill("renshu-1234")
    # page.get_by_role("button", name="ログイン").click()
    # expect(logged_in_suzuki.get_by_role("generic")).to_have_text("suzuki さん")
    print(logged_in_suzuki)
    expect(logged_in_suzuki.locator("#user-name")).to_have_text("suzuki さん")

from playwright.sync_api import Page, expect


def test_news(logged_in: Page) -> None:
    # login(page)
    # time.sleep(1.5)
    # assert page.locator("#news").inner_text() == "金曜日の 17 時から、備品の棚卸しをします"
    expect(logged_in.locator("#news")).to_have_text(
        "金曜日の 17 時から、備品の棚卸しをします"
    )


def test_borrow_page(logged_in: Page) -> None:
    # login(page)
    # page.locator("table > tbody > tr:nth-child(4) > td:nth-child(4) > a").click()
    # assert page.locator("h1").inner_text() == "Web カメラ を借りる"
    logged_in.get_by_role("row", name="Web カメラ").get_by_role("link").click()
    expect(logged_in.get_by_role("heading", name="Web カメラ を借りる")).to_be_visible()


def test_item_count(logged_in: Page) -> None:
    # login(page)
    expect(logged_in.get_by_test_id("item-count")).to_have_text("5 件")

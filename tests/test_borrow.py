import datetime as dt

from playwright.sync_api import Page, expect

from pages.borrow_page import BorrowPage
from pages.item_list_page import ItemListPage


def test_borrow_projector(logged_in: Page) -> None:
    logged_in.get_by_role('row', name='プロジェクター').get_by_role('link').click()
    due = dt.date.today() + dt.timedelta(days=3)
    logged_in.get_by_role('textbox', name='返す日').fill(due.isoformat())
    logged_in.get_by_role('textbox', name='使う目的').fill('会議で使う')
    logged_in.get_by_role('button', name='貸し出しを登録').click()
    expect(logged_in.get_by_role('status')).to_have_text(
        # "プロジェクター を貸し出しました"
        'プロジェクター の貸し出しを登録しました'
    )
    expect(logged_in.get_by_role('row', name='プロジェクター')).to_contain_text(
        '貸出中'
    )


def test_borrow_yesterday(logged_in: Page) -> None:
    logged_in.get_by_role('row', name='延長コード').get_by_role('link').click()
    due = dt.date.today() - dt.timedelta(days=1)
    logged_in.get_by_role('textbox', name='返す日').fill(due.isoformat())
    logged_in.get_by_role('textbox', name='使う目的').fill('会議で使う')
    logged_in.get_by_role('button', name='貸し出しを登録').click()
    expect(logged_in.get_by_role('alert')).to_have_text(
        '返す日は今日以降にしてください'
    )


def test_borrow_projector2(logged_in: Page) -> None:
    ItemListPage(logged_in).open_borrow('プロジェクター')
    due = dt.date.today() + dt.timedelta(days=3)
    BorrowPage(logged_in).borrow(due, '会議で使う')
    expect(logged_in.get_by_role('status')).to_have_text(
        # 'プロジェクター を貸し出しました'
        'プロジェクター の貸し出しを登録しました'
    )
    expect(logged_in.get_by_role('row', name='プロジェクター')).to_contain_text(
        '貸出中'
    )


def test_borrow_yesterday2(logged_in: Page) -> None:
    ItemListPage(logged_in).open_borrow('延長コード')
    due = dt.date.today() - dt.timedelta(days=1)
    BorrowPage(logged_in).borrow(due, '会議で使う')
    expect(logged_in.get_by_role('alert')).to_have_text(
        '返す日は今日以降にしてください'
    )

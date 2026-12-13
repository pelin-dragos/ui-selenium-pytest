"""The navigation bar. It is the same on every page, so it is a part, not a page."""

from shop.pages.base import BasePage, test_id


class Header(BasePage):
    SIGN_IN = test_id("nav-sign-in")
    USER_MENU = test_id("nav-menu")
    SIGN_OUT = test_id("nav-sign-out")

    def user_name(self) -> str:
        return self.text_of(self.USER_MENU)

    def sign_out(self) -> None:
        self.click(self.USER_MENU)
        self.click(self.SIGN_OUT)

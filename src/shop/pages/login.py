from shop.pages.base import BasePage, test_id

# Where the Angular app keeps the token (token-storage.service.ts upstream).
TOKEN_KEY = "auth-token"  # noqa: S105 - the name of the key, not a secret


class LoginPage(BasePage):
    path = "/auth/login"

    EMAIL = test_id("email")
    PASSWORD = test_id("password")
    SUBMIT = test_id("login-submit")
    ERROR = test_id("login-error")

    def sign_in(self, email: str, password: str) -> None:
        self.type_into(self.EMAIL, email)
        self.type_into(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def sign_in_with_token(self, token: str) -> None:
        """Start signed in without using the form, for tests that are about something else.

        Storage belongs to an origin, so a page of the application has to be open first.
        """
        self.open()
        self.driver.execute_script(
            "window.localStorage.setItem(arguments[0], arguments[1]);", TOKEN_KEY, token
        )

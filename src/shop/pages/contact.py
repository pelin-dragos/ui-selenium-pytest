from selenium.webdriver.common.by import By

from shop.pages.base import BasePage, test_id


class ContactPage(BasePage):
    path = "/contact"

    FIRST_NAME = test_id("first-name")
    LAST_NAME = test_id("last-name")
    EMAIL = test_id("email")
    SUBJECT = test_id("subject")
    MESSAGE = test_id("message")
    SUBMIT = test_id("contact-submit")
    SENT = (By.CSS_SELECTOR, ".alert-success")  # the application gives it no test id

    def send(self, first_name: str, last_name: str, email: str, subject: str, text: str) -> None:
        self.type_into(self.FIRST_NAME, first_name)
        self.type_into(self.LAST_NAME, last_name)
        self.type_into(self.EMAIL, email)
        self.select(self.SUBJECT, subject)
        self.type_into(self.MESSAGE, text)
        self.click(self.SUBMIT)

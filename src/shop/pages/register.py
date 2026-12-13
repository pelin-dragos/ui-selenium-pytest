from shop.data import Customer
from shop.pages.base import BasePage, test_id


class RegisterPage(BasePage):
    path = "/auth/register"

    SUBMIT = test_id("register-submit")

    def register(self, customer: Customer) -> None:
        data = customer.registration()
        address = data["address"]
        for field, value in (
            ("first-name", data["first_name"]),
            ("last-name", data["last_name"]),
            ("street", address["street"]),
            ("postal_code", address["postal_code"]),
            ("city", address["city"]),
            ("state", address["state"]),
            ("phone", "0612345678"),
            ("email", data["email"]),
            ("password", data["password"]),
        ):
            self.type_into(test_id(field), value)
        self.select(test_id("country"), address["country"])
        self._set_date(data["dob"])
        self.click(self.SUBMIT)

    def _set_date(self, value: str) -> None:
        """What a date field accepts from the keyboard depends on the browser and its locale,
        so the value is set directly and the events Angular listens to are fired."""
        self.driver.execute_script(
            "arguments[0].value = arguments[1];"
            "for (const name of ['input', 'change', 'blur'])"
            "  arguments[0].dispatchEvent(new Event(name, {bubbles: true}));",
            self.visible(test_id("dob")),
            value,
        )

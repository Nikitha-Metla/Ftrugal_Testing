from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CheckoutPage:
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    FINISH = (By.ID, "finish")
    CONFIRMATION = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def enter_customer_details(self, first_name, last_name, postal_code):
        first = self.wait.until(EC.visibility_of_element_located(self.FIRST_NAME))
        first.clear()
        first.send_keys(first_name)
        self.driver.find_element(*self.LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self.POSTAL_CODE).send_keys(postal_code)
        self.wait.until(EC.element_to_be_clickable(self.CONTINUE)).click()

    def error_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    @staticmethod
    def _amount(locator_text):
        return float(locator_text.split("$")[-1])

    def totals(self):
        item_text = self.wait.until(
            EC.visibility_of_element_located(self.ITEM_TOTAL)
        ).text
        tax_text = self.driver.find_element(*self.TAX).text
        total_text = self.driver.find_element(*self.TOTAL).text
        return (
            self._amount(item_text),
            self._amount(tax_text),
            self._amount(total_text),
        )

    def finish_order(self):
        self.wait.until(EC.element_to_be_clickable(self.FINISH)).click()
        return self.wait.until(
            EC.visibility_of_element_located(self.CONFIRMATION)
        ).text

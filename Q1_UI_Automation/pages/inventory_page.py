from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class InventoryPage:
    TITLE = (By.CSS_SELECTOR, ".title")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    ITEM_CARDS = (By.CLASS_NAME, "inventory_item")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_until_loaded(self):
        self.wait.until(EC.visibility_of_element_located(self.TITLE))
        assert self.driver.current_url.endswith("/inventory.html")
        assert self.driver.find_element(*self.TITLE).text == "Products"

    def add_product(self, product_name):
        cards = self.driver.find_elements(*self.ITEM_CARDS)
        for card in cards:
            name = card.find_element(By.CLASS_NAME, "inventory_item_name").text
            if name == product_name:
                button = card.find_element(By.CSS_SELECTOR, "button")
                self.wait.until(lambda _driver: button.is_enabled())
                button.click()
                return
        raise AssertionError(f"Product not found: {product_name}")

    def cart_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)
        ).text

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

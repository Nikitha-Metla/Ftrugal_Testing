from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_items(self):
        self.wait.until(EC.visibility_of_all_elements_located(self.CART_ITEMS))
        results = []
        for item in self.driver.find_elements(*self.CART_ITEMS):
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price_text = item.find_element(By.CLASS_NAME, "inventory_item_price").text
            results.append((name, float(price_text.replace("$", ""))))
        return results

    def checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()

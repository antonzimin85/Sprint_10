from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:
    TIMEOUT = 60

    def __init__(self, driver):
        self.driver = driver
        driver.maximize_window()

    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, element_locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(element_locator)
        )

    def find_elements(self, element_locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_all_elements_located(element_locator)
        )

    def click_on_element(self, element_locator, timeout=TIMEOUT):
        self.find_element(element_locator, timeout).click()

    def enter_text(self, element_locator, text, timeout=TIMEOUT):
        self.find_element(element_locator, timeout).send_keys(text)

    def return_element_text(self, element_locator, timeout=TIMEOUT):
        return self.find_element(element_locator, timeout).text

    def scroll_to_element(self, element_locator, timeout=TIMEOUT):
        element = self.find_element(element_locator, timeout)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    def hover_on_element(self, element_locator, timeout=TIMEOUT):
        element = self.find_element(element_locator, timeout)
        ActionChains(self.driver).move_to_element(element).perform()

    def wait_element_is_visible(self, element_locator, timeout=TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(element_locator)
        ).is_displayed()

    def get_attribute_of_element(
        self, element_locator, attribute_name, timeout=TIMEOUT
    ):
        element = self.find_element(element_locator, timeout)
        return element.get_attribute(attribute_name)

    def check_element_is_enabled(self, element_locator, timeout=TIMEOUT):
        return self.find_element(element_locator, timeout).is_enabled()

    def check_element_is_visible(self, element_locator, timeout=TIMEOUT):
        return (
            WebDriverWait(self.driver, timeout)
            .until(expected_conditions.visibility_of_element_located(element_locator))
            .is_displayed()
        )

    def check_element_is_not_visible(self, element_locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.invisibility_of_element_located(element_locator)
        )

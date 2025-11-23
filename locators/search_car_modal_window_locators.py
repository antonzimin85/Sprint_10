from selenium.webdriver.common.by import By


class SearchCarModalWindowLocators:

    MODAL_WINDOW_TITLE = (By.XPATH, './/div[@class="order-header-title"]')
    CANCEL_ORDER_BUTTON = (
        By.XPATH,
        './/div[text()="Отменить"]/preceding-sibling::button',
    )
    DETAILS_BUTTON = (By.XPATH, './/div[text()="Детали"]/preceding-sibling::button')
    TIMER = (By.XPATH, './/div[@class="order-header-time"]')
    PROGRESS_BAR = (By.XPATH, './/div[@class="order-progress visible"]')

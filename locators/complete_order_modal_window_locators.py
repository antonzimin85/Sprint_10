from selenium.webdriver.common.by import By


class CompleteOrderModalWindowLocators:

    MODAL_WINDOW_TITLE = (By.XPATH, './/div[@class="order-header-title"]')
    TAXI_NUMBER = (By.XPATH, './/div[@class="number"]')
    TARIFF_PICTURE = (By.XPATH, './/div[@class="order-number"]/img')
    DRIVER_NAME = (By.XPATH, './/div[@style="cursor: default;"]/following-sibling::div')
    DRIVER_AVATAR = (By.XPATH, './/div[@style="cursor: default;"]/img')
    DRIVER_RATING = (By.XPATH, './/div[@class="order-btn-rating"]')
    CANCEL_ORDER_BUTTON = (
        By.XPATH,
        './/div[text()="Отменить"]/preceding-sibling::button',
    )
    DETAILS_BUTTON = (By.XPATH, './/div[text()="Детали"]/preceding-sibling::button')
    PRICE = (By.XPATH, './/div[text()="Еще про поездку"]/following-sibling::div')

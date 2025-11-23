from selenium.webdriver.common.by import By


class RouteOptionsElementLocators:

    OPTIMAL_ROUTE_BUTTON = (By.XPATH, './/div[text()="Оптимальный"]')
    FAST_ROUTE_BUTTON = (By.XPATH, './/div[text()="Быстрый"]')
    OWN_ROUTE_BUTTON = (By.XPATH, './/div[text()="Свой"]')
    CAR_PRICE = (By.XPATH, './/div[@class="text"]')
    ROUTE_DURATION = (By.XPATH, './/div[@class="duration"]')
    MOVEMENT_TYPE_OPTIONS = (
        By.XPATH,
        './/div[@class="types-container"]/div[contains(@class, "type")]',
    )
    CALL_TAXI_BUTTON = (By.XPATH, './/button[text()="Вызвать такси"]')
    DRIVE_TYPE_MOVEMENT_OPTION = (
        By.XPATH,
        './/div[@class="types-container"]/div[contains(@class, "drive")]',
    )
    BOOK_BUTTON = (By.XPATH, './/button[text()="Забронировать"]')

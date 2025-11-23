from selenium.webdriver.common.by import By


class RouteElementLocators:
    A_POINT_ON_MAP = (By.XPATH, './/ymaps[text()="улица Хамовнический Вал, 34"]')
    B_POINT_ON_MAP = (By.XPATH, './/ymaps[text()="Зубовский бульвар, 37"]')

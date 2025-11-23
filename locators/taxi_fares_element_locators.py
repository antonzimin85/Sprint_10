from selenium.webdriver.common.by import By


class TaxiFaresElementLocators:

    ENTER_NUMBER_AND_ORDER_BUTTON = (
        By.XPATH,
        './/span[text()="Ввести номер и заказать"]/parent::button',
    )
    TARIFF_CARDS = (
        By.XPATH,
        './/div[@class="tariff-cards"]/div[contains(@class, "tcard")]',
    )
    ACTIVE_TARIFF_CARD = (By.XPATH, './/div[contains(@class, "tcard active")]')
    TARIFF_CARD = (By.XPATH, './/div[@class="tcard-title" and text()="{}"]')
    TARIFF_PRICE = (
        By.XPATH,
        './/div[@class="tcard-title" and text()="{}"]/following-sibling::div[@class="tcard-price"]',
    )
    TARIFF_TOOLTIP_DESCRIPTION = (
        By.XPATH,
        './/div[text()="{}"]/following-sibling::div[@class="i-dPrefix"]',
    )
    TARIFF_TOOLTIP_ICON = (
        By.XPATH,
        './/div[text()="{}"]/preceding-sibling::button[@customclass="tcard-i"]',
    )
    PHONE_NUMBER_BUTTON = (By.XPATH, './/div[text()="Телефон"]')
    PAYMENT_METHOD_BUTTON = (
        By.XPATH,
        './/div[contains(@class, "pp-button")]/div[text()="Способ оплаты"]',
    )
    COMMENT_INPUT_FIELD = (By.ID, "comment")
    ORDER_REQUIREMENTS_BUTTON = (By.XPATH, './/div[text()="Требования к заказу"]')
    TABLE_FOR_LAPTOP_TOGGLE = (By.XPATH, './/span[contains(@class, "slider")]')

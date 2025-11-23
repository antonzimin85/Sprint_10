import allure

from data.taxi_fares_test_data import TaxiFaresTestData
from locators.taxi_fares_element_locators import TaxiFaresElementLocators
from pages.base_page import BasePage


class TaxiFaresElement(BasePage):

    @staticmethod
    def get_tariff_card_locator_by_tariff_name(tariff_card_locator, tariff_name):
        by, locator = tariff_card_locator
        return by, locator.format(tariff_name)

    @staticmethod
    def get_tariff_price_locator_by_tariff_name(tariff_price_locator, tariff_name):
        by, locator = tariff_price_locator
        return by, locator.format(tariff_name)

    @staticmethod
    def get_tooltip_locator_by_tariff(tooltip_locator, tariff):
        by, locator = tooltip_locator
        return by, locator.format(tariff)

    @staticmethod
    def get_tooltip_description_locator_by_tariff(tooltip_description_locator, tariff):
        by, locator = tooltip_description_locator
        return by, locator.format(tariff)

    @allure.step("Дожидаемся загрузки тарифов")
    def wait_taxi_fares_element_is_displayed(self):
        self.wait_element_is_visible(TaxiFaresElementLocators.PAYMENT_METHOD_BUTTON)

    @allure.step("Получаем цену тарифа")
    def get_tariff_price(self, tariff_name):
        element_locator = self.get_tariff_price_locator_by_tariff_name(
            TaxiFaresElementLocators.TARIFF_PRICE, tariff_name
        )
        price = self.return_element_text(element_locator).replace(" ", "")
        return price

    @allure.step("Переключаем тариф")
    def select_taxi_tariff(self, tariff_name):
        element_locator = self.get_tariff_card_locator_by_tariff_name(
            TaxiFaresElementLocators.TARIFF_CARD, tariff_name
        )
        self.click_on_element(element_locator)

    @allure.step("Наводим курсов на tooltip")
    def hover_on_tooltip(self, tariff):
        element_locator = self.get_tooltip_locator_by_tariff(
            TaxiFaresElementLocators.TARIFF_TOOLTIP_ICON, tariff
        )
        self.hover_on_element(element_locator)

    @allure.step("Получаем текст описания тарифа с tooltip")
    def get_tooltip_description_text(self, tariff):
        element_locator = self.get_tooltip_description_locator_by_tariff(
            TaxiFaresElementLocators.TARIFF_TOOLTIP_DESCRIPTION, tariff
        )
        return self.return_element_text(element_locator)

    @allure.step('Кликаем по кнопке "Требования к заказу"')
    def click_on_order_requirement_button(self):
        self.scroll_to_element(TaxiFaresElementLocators.ORDER_REQUIREMENTS_BUTTON)
        self.click_on_element(TaxiFaresElementLocators.ORDER_REQUIREMENTS_BUTTON)

    @allure.step('Включаем toggle "Столик для ноутбука"')
    def turn_on_table_for_laptop_toggle(self):
        self.click_on_element(TaxiFaresElementLocators.TABLE_FOR_LAPTOP_TOGGLE)

    @allure.step('Кликаем по кнопке "Ввести номер и заказать"')
    def click_on_enter_phone_and_order_button(self):
        self.click_on_element(TaxiFaresElementLocators.ENTER_NUMBER_AND_ORDER_BUTTON)

    @allure.step(
        "Проверка, что текст описания тарифа на tooltip соответствует ожидаемому"
    )
    def check_tooltip_description_text(self, tariff, description):
        self.select_taxi_tariff(tariff)
        self.hover_on_tooltip(tariff)
        actual_description = self.get_tooltip_description_text(tariff)
        assert actual_description == description

    @allure.step("Проверка, что блок с тарифами отображается")
    def check_taxi_fares_are_displayed(self):
        taxi_tariff_cards = self.find_elements(TaxiFaresElementLocators.TARIFF_CARDS)
        assert len(taxi_tariff_cards) == len(TaxiFaresTestData.TAXI_TARIFF)

    @allure.step("Проверка, что отображается активный тариф")
    def check_active_tariff_is_displayed(self):
        assert self.check_element_is_visible(
            TaxiFaresElementLocators.ACTIVE_TARIFF_CARD
        )

    @allure.step("Проверка, что отображается поле ввода телефона")
    def check_phone_input_field_is_displayed(self):
        assert self.check_element_is_visible(
            TaxiFaresElementLocators.PHONE_NUMBER_BUTTON
        )

    @allure.step("Проверка, что отображается кнопка способа оплаты")
    def check_payment_method_button_is_displayed(self):
        assert self.check_element_is_visible(
            TaxiFaresElementLocators.PAYMENT_METHOD_BUTTON
        )

    @allure.step("Проверка, что отображается поле для ввода комментария")
    def check_comment_input_field_is_displayed(self):
        assert self.check_element_is_visible(
            TaxiFaresElementLocators.COMMENT_INPUT_FIELD
        )

    @allure.step("Проверка, что отображается кнопка требования к заказу")
    def check_order_requirements_button_is_displayed(self):
        assert self.check_element_is_visible(
            TaxiFaresElementLocators.ORDER_REQUIREMENTS_BUTTON
        )

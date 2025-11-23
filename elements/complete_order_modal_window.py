import allure

from locators.complete_order_modal_window_locators import (
    CompleteOrderModalWindowLocators,
)
from pages.base_page import BasePage


class CompleteOrderModalWindow(BasePage):

    @allure.step('Кликаем по кнопке "Детали"')
    def click_on_details_button(self):
        self.click_on_element(CompleteOrderModalWindowLocators.DETAILS_BUTTON)

    @allure.step('Кликаем по кнопке "Отменить"')
    def click_on_cancel_button(self):
        self.click_on_element(CompleteOrderModalWindowLocators.CANCEL_ORDER_BUTTON)

    @allure.step("Проверяем, что отображаются элементы окна совершенного заказа")
    def check_complete_order_modal_window_elements_are_displayed(self):
        assert (
            self.check_element_is_visible(
                CompleteOrderModalWindowLocators.MODAL_WINDOW_TITLE
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.TAXI_NUMBER
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.TARIFF_PICTURE
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.DRIVER_NAME
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.DRIVER_AVATAR
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.DRIVER_RATING
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.CANCEL_ORDER_BUTTON
            )
            and self.check_element_is_visible(
                CompleteOrderModalWindowLocators.DETAILS_BUTTON
            )
        )

    @allure.step("Проверяем, что стоимость соответствует выбранному тарифу")
    def check_price_in_details_price_is_the_same(self, expected_price):
        price_in_details = (
            self.return_element_text(CompleteOrderModalWindowLocators.PRICE)
            .split("-")[1]
            .strip()
        )
        assert expected_price == price_in_details

    @allure.step("Проверяем, что окно совершенного заказа не отображается")
    def check_complete_order_modal_window_is_not_visible(self):
        assert self.check_element_is_not_visible(
            CompleteOrderModalWindowLocators.CANCEL_ORDER_BUTTON
        )

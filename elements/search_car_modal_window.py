import allure

from locators.complete_order_modal_window_locators import (
    CompleteOrderModalWindowLocators,
)
from locators.search_car_modal_window_locators import SearchCarModalWindowLocators
from pages.base_page import BasePage


class SearchCarModalWindow(BasePage):

    @allure.step(
        "Дожидаемся окончания таймера поиска машины и отображения окна совершенного заказа"
    )
    def wait_search_car_timer_id_ended_and_complete_order_modal_window_is_displayed(
        self,
    ):
        self.wait_element_is_visible(
            CompleteOrderModalWindowLocators.CANCEL_ORDER_BUTTON
        )

    @allure.step('Проверяем, что отображается заголовок окна "Поиск машины"')
    def check_search_car_modal_window_title_is_displayed(self):
        assert self.check_element_is_visible(
            SearchCarModalWindowLocators.MODAL_WINDOW_TITLE
        )

    @allure.step("Проверяем, что отображается тайм обратного отсчета")
    def check_search_car_modal_window_timer_is_displayed(self):
        assert self.check_element_is_visible(SearchCarModalWindowLocators.TIMER)

    @allure.step('Проверяем, что отображаются кнопки "Отменить" и "Детали"')
    def check_search_car_modal_window_cancel_and_details_buttons_are_displayed(self):
        assert self.check_element_is_visible(
            SearchCarModalWindowLocators.CANCEL_ORDER_BUTTON
        ) and self.check_element_is_visible(SearchCarModalWindowLocators.DETAILS_BUTTON)

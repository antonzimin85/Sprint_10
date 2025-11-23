import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Вводим адрес в поле "Откуда"')
    def enter_from_address(self, from_address):
        self.enter_text(MainPageLocators.FROM_INPUT_FIELD, from_address)

    @allure.step('Вводим адрес в поле "Куда"')
    def enter_to_address(self, to_address):
        self.enter_text(MainPageLocators.TO_INPUT_FIELD, to_address)

    @allure.step("Заполняем маршрут")
    def fill_route(self, from_address, to_address):
        self.enter_from_address(from_address)
        self.enter_to_address(to_address)

    @allure.step("Проверяем, что точка A отображается на карте")
    def check_route_start_point_is_displayed(self):
        assert self.check_element_is_visible(
            MainPageLocators.FROM_INPUT_FIELD
        ), "Точка А не отображается на карте"

    @allure.step("Проверяем, что точка B отображается на карте")
    def check_route_end_point_is_displayed(self):
        assert self.check_element_is_visible(
            MainPageLocators.TO_INPUT_FIELD
        ), "Точка Б не отображается на карте"

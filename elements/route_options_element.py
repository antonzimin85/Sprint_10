import allure

from locators.route_options_element_locators import RouteOptionsElementLocators
from pages.base_page import BasePage


class RouteOptionsElement(BasePage):

    CAR_PRICE_TEXT_IDENTICAL_ADDRESSES = "Авто Бесплатно"
    ROUTE_DURATION_TEXT_IDENTICAL_ADDRESSES = "В пути 0 мин."

    @allure.step('Выбираем "Оптимальный" вариант маршрута')
    def select_optimal_route_option(self):
        self.click_on_element(RouteOptionsElementLocators.OPTIMAL_ROUTE_BUTTON)

    @allure.step('Выбираем "Быстрый" вариант маршрута')
    def select_fast_route_option(self):
        self.click_on_element(RouteOptionsElementLocators.FAST_ROUTE_BUTTON)

    @allure.step('Выбираем "Свой" вариант маршрута')
    def select_own_route_option(self):
        self.click_on_element(RouteOptionsElementLocators.OWN_ROUTE_BUTTON)

    @allure.step("Получаем текст стоимости автомобиля")
    def get_car_price_text(self):
        return self.return_element_text(RouteOptionsElementLocators.CAR_PRICE)

    @allure.step("Получаем текст длительности маршрута")
    def get_route_duration_text(self):
        return self.return_element_text(RouteOptionsElementLocators.ROUTE_DURATION)

    @allure.step('Переключаемся на тип передвижения "Драйв"')
    def select_drive_type_of_movement(self):
        self.click_on_element(RouteOptionsElementLocators.DRIVE_TYPE_MOVEMENT_OPTION)

    @allure.step('Кликаем по кнопке "Вызвать такси"')
    def click_on_call_taxi_button(self):
        self.click_on_element(RouteOptionsElementLocators.CALL_TAXI_BUTTON)

    @allure.step("Проверяем, что отображается блок выбора опций маршрута")
    def check_route_options_element_is_displayed(self):
        assert self.check_element_is_visible(
            RouteOptionsElementLocators.FAST_ROUTE_BUTTON
        )

    @allure.step(
        "Проверяем, что отображается текст на блоке выбора опций маршрута для одинаковых адресов"
    )
    def check_text_for_identical_addresses_is_displayed(self):
        assert (
            self.get_car_price_text() == self.CAR_PRICE_TEXT_IDENTICAL_ADDRESSES
            and self.get_route_duration_text()
            == self.ROUTE_DURATION_TEXT_IDENTICAL_ADDRESSES
        )

    @allure.step('Проверяем, что активен "Оптимальный" тип маршрута')
    def check_optimal_route_option_is_active(self):
        element_classes = self.get_attribute_of_element(
            RouteOptionsElementLocators.OPTIMAL_ROUTE_BUTTON, "class"
        )
        assert "active" in element_classes

    @allure.step('Проверяем, что активен "Свой" тип маршрута')
    def check_own_route_option_is_active(self):
        element_classes = self.get_attribute_of_element(
            RouteOptionsElementLocators.OWN_ROUTE_BUTTON, "class"
        )
        assert "active" in element_classes

    @allure.step(
        "Проверяем, что стоимость автомобиля и длительность маршрута изменились"
    )
    def check_car_price_and_route_duration_are_changed(
        self, initial_car_price, initial_route_duration
    ):
        current_car_price = self.get_car_price_text()
        current_route_duration = self.get_route_duration_text()
        assert (
            current_car_price != initial_car_price
            and current_route_duration != initial_route_duration
        )

    @allure.step("Проверяем, что типы передвижения активны")
    def check_type_of_movement_options_are_active(self):
        movement_type_options = self.find_elements(
            RouteOptionsElementLocators.MOVEMENT_TYPE_OPTIONS
        )
        for option in movement_type_options:
            element_classes = option.get_attribute("class")
            assert "disabled" not in element_classes

    @allure.step('Проверяем, что кнопка "Вызвать такси" активна')
    def check_call_taxi_button_is_enabled(self):
        assert self.check_element_is_enabled(
            RouteOptionsElementLocators.CALL_TAXI_BUTTON
        )

    @allure.step('Проверяем, что кнопка "Забронировать" активна')
    def check_book_button_is_enabled(self):
        assert self.check_element_is_enabled(RouteOptionsElementLocators.BOOK_BUTTON)

import allure
import pytest


class TestOrderTaxiPreparation:

    @allure.title("Проверка оптимального типа маршрута")
    @allure.description(
        "Проверка, что при выборе оптимального типа маршрута изменяются цена и время в пути"
    )
    # @pytest.mark.xfail(reason='Время в пути не меняется при выборе другого типа маршрута из-за бага в приложении')
    def test_switch_fast_optimal_route_price_duration_are_changed(
        self, route_options_element_different_addresses
    ):
        initial_car_price = (
            route_options_element_different_addresses.get_car_price_text()
        )
        initial_route_duration = (
            route_options_element_different_addresses.get_route_duration_text()
        )
        route_options_element_different_addresses.select_optimal_route_option()
        route_options_element_different_addresses.check_optimal_route_option_is_active()
        route_options_element_different_addresses.check_car_price_and_route_duration_are_changed(
            initial_car_price, initial_route_duration
        )

    @allure.title("Проверка своего типа маршрута")
    @allure.description(
        'Проверка, что при переключении на "Свой" тип маршрута становятся активными типа передвижения'
    )
    def test_switch_own_route_types_of_movement_are_active(
        self, route_options_element_different_addresses
    ):
        route_options_element_different_addresses.select_own_route_option()
        route_options_element_different_addresses.check_own_route_option_is_active()
        route_options_element_different_addresses.check_type_of_movement_options_are_active()

    @allure.title('Проверка кнопки "Вызвать такси" для быстрого типа маршрута')
    @allure.description(
        'Проверка, что при переключении на "Быстрый" тип маршрута активна кнопка "Вызвать такси"'
    )
    def test_switch_fast_route_call_taxi_button_is_active(
        self, route_options_element_different_addresses
    ):
        route_options_element_different_addresses.select_fast_route_option()
        route_options_element_different_addresses.check_call_taxi_button_is_enabled()

    @allure.title(
        'Проверка кнопки "Забронировать" для своего типа маршрута и типа передвижения "Драйв"'
    )
    @allure.description(
        'Проверка, что при переключении на "Свой" тип маршрута и выборе типа передвижения "Драйв" активна кнопка "Забронировать"'
    )
    def test_select_drive_type_of_movement_call_taxi_button_is_active(
        self, route_options_element_different_addresses
    ):
        route_options_element_different_addresses.select_own_route_option()
        route_options_element_different_addresses.select_drive_type_of_movement()
        route_options_element_different_addresses.check_book_button_is_enabled()

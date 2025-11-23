import allure


class TestRouteOptions:

    @allure.title("Проверка блока выбора маршрута")
    @allure.description(
        "Проверяем, что блок выбора маршрута отображается после ввода адресов"
    )
    def test_route_options_element_different_addresses_are_entered_element_is_displayed(
        self, route_options_element_different_addresses
    ):
        route_options_element_different_addresses.check_route_options_element_is_displayed()

    @allure.title("Проверка блока выбора маршрута при вводе одинаковых адресов")
    @allure.description(
        "Проверяем, что при вводе одинаковых адресов отображается корректный текст"
    )
    def test_route_options_element_identical_addresses_are_entered_element_is_displayed(
        self, route_options_element_identical_addresses
    ):
        route_options_element_identical_addresses.check_text_for_identical_addresses_is_displayed()

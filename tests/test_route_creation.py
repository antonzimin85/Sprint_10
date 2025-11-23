import allure

from data.route_test_data import RouteTestData


class TestRouteCreation:

    @allure.title("Проверка построения маршрута от точки А до точки Б")
    @allure.description(
        'Проверка, что при вводе адресов в поля "Откуда" и "Куда" строится маршрут'
    )
    def test_create_route_different_addresses_route_is_created(self, main_page):
        main_page.fill_route(
            RouteTestData.TEST_ADDRESS_TO, RouteTestData.TEST_ADDRESS_FROM
        )
        main_page.check_route_start_point_is_displayed()
        main_page.check_route_end_point_is_displayed()

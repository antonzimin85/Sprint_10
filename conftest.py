import pytest
from selenium import webdriver

from config import BASE_URL
from data.route_test_data import RouteTestData
from elements.complete_order_modal_window import CompleteOrderModalWindow
from elements.route_options_element import RouteOptionsElement
from elements.search_car_modal_window import SearchCarModalWindow
from elements.taxi_fares_element import TaxiFaresElement
from pages.main_page import MainPage


@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Chrome()

    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    main_page = MainPage(driver)
    main_page.open_url(BASE_URL)
    return main_page


@pytest.fixture(scope="function")
def route_options_element(driver):
    route_options_element = RouteOptionsElement(driver)
    return route_options_element


@pytest.fixture(scope="function")
def search_car_modal_window(driver):
    search_car_modal_window = SearchCarModalWindow(driver)
    return search_car_modal_window


@pytest.fixture(scope="function")
def complete_order_modal_window(driver):
    complete_order_modal_window = CompleteOrderModalWindow(driver)
    return complete_order_modal_window


@pytest.fixture(scope="function")
def route_options_element_different_addresses(driver, main_page, route_options_element):
    main_page.fill_route(RouteTestData.TEST_ADDRESS_FROM, RouteTestData.TEST_ADDRESS_TO)
    return route_options_element


@pytest.fixture(scope="function")
def route_options_element_identical_addresses(driver, main_page, route_options_element):
    main_page.fill_route(RouteTestData.TEST_ADDRESS_TO, RouteTestData.TEST_ADDRESS_TO)
    return route_options_element


@pytest.fixture(scope="function")
def taxi_fares_element(driver, main_page, route_options_element):
    main_page.fill_route(RouteTestData.TEST_ADDRESS_FROM, RouteTestData.TEST_ADDRESS_TO)
    route_options_element.select_fast_route_option()
    route_options_element.click_on_call_taxi_button()
    taxi_fares_element = TaxiFaresElement(driver)
    return taxi_fares_element


@pytest.fixture(scope="function")
def taxi_order_search_car(
    driver, main_page, taxi_fares_element, search_car_modal_window
):
    taxi_fares_element.wait_taxi_fares_element_is_displayed()
    taxi_fares_element.click_on_order_requirement_button()
    taxi_fares_element.turn_on_table_for_laptop_toggle()
    taxi_fares_element.click_on_enter_phone_and_order_button()
    return search_car_modal_window


@pytest.fixture(scope="function")
def taxi_order_complete_order_window(
    driver, taxi_order_search_car, complete_order_modal_window
):
    taxi_order_search_car.wait_search_car_timer_id_ended_and_complete_order_modal_window_is_displayed()
    return complete_order_modal_window


@pytest.fixture(scope="function")
def taxi_order_complete_order_window_with_tariff_price(
    driver,
    main_page,
    taxi_fares_element,
    search_car_modal_window,
    complete_order_modal_window,
):
    taxi_fares_element.wait_taxi_fares_element_is_displayed()
    tariff_price = taxi_fares_element.get_tariff_price("Рабочий")
    taxi_fares_element.click_on_order_requirement_button()
    taxi_fares_element.turn_on_table_for_laptop_toggle()
    taxi_fares_element.click_on_enter_phone_and_order_button()
    search_car_modal_window.wait_search_car_timer_id_ended_and_complete_order_modal_window_is_displayed()
    return complete_order_modal_window, tariff_price

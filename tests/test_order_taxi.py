import allure
import pytest

from data.taxi_fares_test_data import TaxiFaresTestData


class TestOrderTaxi:

    @allure.title("Проверка отображения тарифов")
    @allure.description("Проверка, что отображаются все тарифы и активный тариф")
    def test_order_taxi_all_fares_and_active_are_displayed(self, taxi_fares_element):
        taxi_fares_element.check_taxi_fares_are_displayed()
        taxi_fares_element.check_active_tariff_is_displayed()

    @allure.title("Проверка описания тарифов")
    @allure.description("Проверка, что для каждого тарифа отображается верное описание")
    @pytest.mark.xfail(reason="Описание тарифов Сонный и Разговорчивый перепутаны")
    @pytest.mark.parametrize("tariff, description", TaxiFaresTestData.TAXI_TARIFF)
    def test_tooltip_description_description_is_correct(
        self, taxi_fares_element, tariff, description
    ):
        taxi_fares_element.check_tooltip_description_text(tariff, description)

    @allure.title("Проверка отображения элементов в блоке под тарифами")
    @allure.description(
        "Проверка, что отображаются Телефон, Способ оплаты, Комментарий водителю, Требования к заказу"
    )
    def test_additional_fields_under_fares_block_are_displayed(
        self, taxi_fares_element
    ):
        taxi_fares_element.check_phone_input_field_is_displayed()
        taxi_fares_element.check_payment_method_button_is_displayed()
        taxi_fares_element.check_comment_input_field_is_displayed()
        taxi_fares_element.check_order_requirements_button_is_displayed()

    @allure.title("Проверка отображения элементов на окне поиск машины")
    @allure.description("Проверка, что на окне поиска машины отображаются элементы")
    def test_car_search_modal_window_elements_are_displayed(
        self, taxi_order_search_car
    ):
        taxi_order_search_car.check_search_car_modal_window_title_is_displayed()
        taxi_order_search_car.check_search_car_modal_window_timer_is_displayed()
        taxi_order_search_car.check_search_car_modal_window_cancel_and_details_buttons_are_displayed()

    @allure.title("Проверка отображения элементов на окне совершенного заказа")
    @allure.description(
        "Проверка, что на окне совершенного заказа отображаются элементы"
    )
    def test_complete_order_modal_window_elements_are_displayed(
        self, taxi_order_complete_order_window
    ):
        taxi_order_complete_order_window.check_complete_order_modal_window_elements_are_displayed()

    @allure.title("Проверка стоимости в деталях заказа")
    @allure.description(
        "Проверка, что стоимость в деталях заказа соответствует выбранному тарифу"
    )
    def test_price_in_complete_order_modal_window_is_correct(
        self, taxi_order_complete_order_window_with_tariff_price
    ):
        complete_order_window, expected_price = (
            taxi_order_complete_order_window_with_tariff_price
        )
        complete_order_window.click_on_details_button()
        complete_order_window.check_price_in_details_price_is_the_same(expected_price)

    @allure.title('Проверка кнопки "Отменить" на окне совершенного заказа')
    @allure.description(
        'Проверка, что при нажатии кнопки "Отменить" окно совершенного заказа закрывается'
    )
    @pytest.mark.xfail(
        reason='Кнопка "Отменить" на окне совершенного заказа не работает'
    )
    def test_cancel_button_on_click_complete_order_modal_window_is_closed(
        self, taxi_order_complete_order_window
    ):
        taxi_order_complete_order_window.click_on_cancel_button()
        taxi_order_complete_order_window.check_complete_order_modal_window_is_not_visible()

import allure

from pages.base_page import BasePage


class RouteElement(BasePage):

    @allure.step("Проверка, что точка А отображается на карте")
    def check_is_point_a_displayed(self):
        return self.is_element_displayed(self.locators.POINT_A_ON_MAP)

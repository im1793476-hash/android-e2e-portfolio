from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ControlsPage(BasePage):
    TEXT_BOX = (AppiumBy.ID, "io.appium.android.apis:id/edit")

    def type_text(self, text):
        self.find(self.TEXT_BOX).send_keys(text)
        return self

    def text_value(self):
        return self.find(self.TEXT_BOX).text
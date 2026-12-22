from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class PreferencePage(BasePage):
    CHECKBOX = (AppiumBy.ID, "android:id/checkbox")

    def is_checked(self):
        return self.find(self.CHECKBOX).get_attribute("checked") == "true"

    def toggle(self):
        self.tap(self.CHECKBOX)
        return self
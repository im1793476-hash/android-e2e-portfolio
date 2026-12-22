from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class ViewsPage(BasePage):
    def has_item(self, name):
        return self.find((AppiumBy.ACCESSIBILITY_ID, name)).is_displayed()

    def scroll_to(self, text):
        return self.driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            "new UiScrollable(new UiSelector().scrollable(true))"
            f'.scrollIntoView(new UiSelector().text("{text}"))',
        )
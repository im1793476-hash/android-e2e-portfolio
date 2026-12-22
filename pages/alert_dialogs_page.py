from appium.webdriver.common.appiumby import AppiumBy
from pages.base_page import BasePage


class AlertDialogsPage(BasePage):
    OK_CANCEL_BUTTON = (AppiumBy.ID, "io.appium.android.apis:id/two_buttons")
    ALERT_TITLE = (AppiumBy.ID, "android:id/alertTitle")
    OK_BUTTON = (AppiumBy.ID, "android:id/button1")

    def open_ok_cancel_dialog(self):
        self.tap(self.OK_CANCEL_BUTTON)
        return self

    def is_dialog_shown(self):
        return self.find(self.ALERT_TITLE).is_displayed()

    def press_ok(self):
        self.tap(self.OK_BUTTON)
        return self

    def is_dialog_closed(self):
        return self.wait_gone(self.ALERT_TITLE)
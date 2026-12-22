from pages.base_page import BasePage
from pages.alert_dialogs_page import AlertDialogsPage
from pages.controls_page import ControlsPage
from pages.views_page import ViewsPage
from pages.preference_page import PreferencePage


class HomePage(BasePage):
    def open_alert_dialogs(self):
        self.tap_menu("App")
        self.tap_menu("Alert Dialogs")
        return AlertDialogsPage(self.driver)

    def open_light_theme_controls(self):
        self.tap_menu("Views")
        self.tap_menu("Controls")
        self.tap_menu("1. Light Theme")
        return ControlsPage(self.driver)

    def open_views(self):
        self.tap_menu("Views")
        return ViewsPage(self.driver)

    def open_preference_dependencies(self):
        self.tap_menu("Preference")
        self.tap_menu("3. Preference dependencies")
        return PreferencePage(self.driver)
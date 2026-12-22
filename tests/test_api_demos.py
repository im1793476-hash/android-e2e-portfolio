from pages.home_page import HomePage


def test_alert_dialog_shows_title(driver):
    alert = HomePage(driver).open_alert_dialogs().open_ok_cancel_dialog()
    assert alert.is_dialog_shown()


def test_alert_dialog_closes_on_ok(driver):
    alert = HomePage(driver).open_alert_dialogs().open_ok_cancel_dialog()
    alert.press_ok()
    assert alert.is_dialog_closed()


def test_text_input(driver):
    controls = HomePage(driver).open_light_theme_controls()
    controls.type_text("hello appium")
    assert controls.text_value() == "hello appium"


def test_scroll_to_webview(driver):
    item = HomePage(driver).open_views().scroll_to("WebView")
    assert item.is_displayed()


def test_checkbox_toggle(driver):
    pref = HomePage(driver).open_preference_dependencies()
    before = pref.is_checked()
    pref.toggle()
    assert pref.is_checked() != before
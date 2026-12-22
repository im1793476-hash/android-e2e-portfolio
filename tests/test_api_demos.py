from appium.webdriver.common.appiumby import AppiumBy


def test_alert_dialog_shows_title(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "App").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Alert Dialogs").click()
    driver.find_element(AppiumBy.ID, "io.appium.android.apis:id/two_buttons").click()
    title = driver.find_element(AppiumBy.ID, "android:id/alertTitle")
    assert title.is_displayed()


def test_alert_dialog_closes_on_ok(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "App").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Alert Dialogs").click()
    driver.find_element(AppiumBy.ID, "io.appium.android.apis:id/two_buttons").click()
    driver.find_element(AppiumBy.ID, "android:id/button1").click()
    assert len(driver.find_elements(AppiumBy.ID, "android:id/alertTitle")) == 0


def test_text_input(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Views").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Controls").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "1. Light Theme").click()
    box = driver.find_element(AppiumBy.ID, "io.appium.android.apis:id/edit")
    box.send_keys("hello appium")
    assert box.text == "hello appium"


def test_scroll_to_webview(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Views").click()
    item = driver.find_element(
        AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiScrollable(new UiSelector().scrollable(true))'
        '.scrollIntoView(new UiSelector().text("WebView"))',
    )
    assert item.is_displayed()


def test_checkbox_toggle(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Preference").click()
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "3. Preference dependencies").click()
    checkbox = driver.find_element(AppiumBy.ID, "android:id/checkbox")
    before = checkbox.get_attribute("checked")
    checkbox.click()
    after = checkbox.get_attribute("checked")
    assert before != after
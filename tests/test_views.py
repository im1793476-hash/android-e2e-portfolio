from appium.webdriver.common.appiumby import AppiumBy

def test_views_menu_opens(driver):
    driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Views").click()
    assert driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Animation").is_displayed()
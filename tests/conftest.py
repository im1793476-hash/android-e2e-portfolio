import os, pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture
def driver():
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.device_name = "emulator-5554"
    opts.app = os.path.abspath("apps/ApiDemos-debug.apk")
    opts.set_capability("appium:noSign", True)
    d = webdriver.Remote("http://127.0.0.1:4723", options=opts)
    d.implicitly_wait(5)
    yield d
    d.quit()
from pages.home_page import HomePage


def test_views_menu_opens(driver):
    views = HomePage(driver).open_views()
    assert views.has_item("Animation")
import pytest

from Pages.Views_Section import ViewsSection
from utils.logger import get_logger

logger = get_logger("TestViewsSection")

@pytest.mark.views
@pytest.mark.views_menu_navigation
def test_views_navigation(driver):
    views = ViewsSection(driver)

    result = views.validate_views_navigation_flow()

    assert result["title"] == "API Demos"
    assert result["page_loaded"] is True
    assert result["menu_count"] > 0


@pytest.mark.views
@pytest.mark.views_animation_navigation
def test_animation_navigation(driver):
    views = ViewsSection(driver)

    transition_results, interpolator_results, push_results, shake_text = views.validate_all_animation_navigation_flow()

    assert len(transition_results) > 0
    for result in transition_results:
        assert result["status"] == "Passed"

    assert len(interpolator_results) > 0
    for result in interpolator_results:
        assert result["status"] == "Passed"

    assert len(push_results) > 0
    for result in push_results:
        assert result["status"] == "Passed"

    assert shake_text is not None
    

@pytest.mark.views
@pytest.mark.views_auto_all
def test_auto_complete_all_flows(driver):
    views = ViewsSection(driver)
    invalid_text = "xyz123"
    top           = ["Brazil", "Denmark", "Kenya"]
    bottom        = ["Cambodia", "Cameroon", "Canada"]
    scroll_c      = ["Jamaica", "Cape Verde", "Kenya"]
    contacts      = ["APPIUM INSPECTOR", "SELENIUM WEBDRIVER", "PYTHON TESTER"]
    contacts_hint = ["*APPIUM INSPECTOR", "*SELENIUM WEBDRIVER", "*PYTHON TESTER"]
    multi         = ["Brazil", "Canada", "Denmark"]

    r = views.validate_all_auto_complete_flows(top, bottom, scroll_c, contacts, contacts_hint, multi, invalid_text)

    for c in top:
        assert r["screen_top"][c]["selected"], f"Top {c}: {r['screen_top'][c]['value']}"
    assert r["screen_top"]["invalid_preserved"]
    for c in bottom:
        assert r["screen_bottom"][c]["selected"], f"Bottom {c}: {r['screen_bottom'][c]['value']}"
    assert r["screen_bottom"]["invalid_preserved"]
    for box in ("textbox1", "textbox2"):
        for c in scroll_c:
            assert r["scroll"][box][c]["selected"], f"Scroll {box} {c}: {r['scroll'][box][c]['value']}"
        assert r["scroll"][box]["invalid_preserved"]
    for name in contacts:
        assert r["contacts"][name]["selected"], f"Contacts {name}: {r['contacts'][name]['value']}"
    assert r["contacts"]["invalid_preserved"]
    for name in contacts_hint:
        assert r["contacts_hint"][name]["selected"], f"Hint {name}: {r['contacts_hint'][name]['value']}"
    assert r["contacts_hint"]["invalid_preserved"]
    for c in multi:
        assert r["multiple"][c]["selected"], f"Multi {c}: {r['multiple'][c]['value']}"
    assert r["multiple"]["invalid_preserved"]


@pytest.mark.views
@pytest.mark.date_widgets
def test_drag_clock_from_9_to_15(driver):

    views = ViewsSection(driver)

    logger.info(
        "Verifying user can drag clock hand from 9 to 15 in Date Widgets Inline view"
    )

    logger.info("Navigating to Date Widgets")

    result = views.navigate_to_date_widgets()

    assert result is True, \
        "Failed to drag clock hand from 9 to 15"
    
    
@pytest.mark.views
@pytest.mark.drag_and_drop
def test_drag_and_drop(driver):

    views = ViewsSection(driver)

    logger.info("Verifying user can perform drag and drop action")

    logger.info("Navigating to Drag and Drop view")

    result = views.navigate_to_drag_and_drop()

    assert result == "Dropped!", \
        f"Unexpected drag and drop result text: {result}"
    
    
@pytest.mark.views
@pytest.mark.expandable_lists
def test_long_press_arnold_and_select_sample_action(driver):

    views = ViewsSection(driver)

    logger.info("Navigating to Expandable Lists")

    result = views.navigate_to_expandable_lists()

    assert result is True, \
        "Sample menu was not displayed after long pressing Arnold"

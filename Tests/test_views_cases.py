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

    for section, results in (("transition", transition_results),
                             ("interpolator", interpolator_results),
                             ("push", push_results)):
        assert len(results) > 0, f"No {section} options were found"

        for result in results:
            assert result["status"] == "Passed", f"{section} option failed: {result['option']}"

    assert shake_text is not None


@pytest.mark.views
@pytest.mark.views_auto_all
def test_auto_complete_all_flows(driver):
    views = ViewsSection(driver)

    invalid_text = "xyz123"
    top = ["Brazil", "Denmark", "Kenya"]
    bottom = ["Cambodia", "Cameroon", "Canada"]
    scroll_c = ["Jamaica", "Cape Verde", "Kenya"]
    contacts = ["APPIUM INSPECTOR", "SELENIUM WEBDRIVER", "PYTHON TESTER"]
    contacts_hint = ["*APPIUM INSPECTOR", "*SELENIUM WEBDRIVER", "*PYTHON TESTER"]
    multi = ["Brazil", "Canada", "Denmark"]

    result = views.validate_all_auto_complete_flows(top, bottom, scroll_c, contacts, contacts_hint, multi, invalid_text)

    sections = [
        ("screen_top", top),
        ("screen_bottom", bottom),
        ("contacts", contacts),
        ("contacts_hint", contacts_hint),
        ("multiple", multi)
    ]

    for section, values in sections:
        for value in values:
            assert result[section][value]["selected"], f"{section} {value}: {result[section][value]['value']}"

        assert result[section]["invalid_preserved"], f"{section} did not keep the invalid text"

    for box in ("textbox1", "textbox2"):
        for country in scroll_c:
            assert result["scroll"][box][country]["selected"], \
                f"scroll {box} {country}: {result['scroll'][box][country]['value']}"

        assert result["scroll"][box]["invalid_preserved"], f"scroll {box} did not keep the invalid text"


@pytest.mark.views
@pytest.mark.buttons
def test_all_buttons_functionality(driver):
    views = ViewsSection(driver)

    logger.info("Verifying Normal, Small and Toggle buttons on the Buttons view")

    result = views.validate_all_buttons_flow()

    for button in ("normal", "small"):
        assert result[button]["displayed"], f"{button} button is not displayed"
        assert result[button]["enabled"], f"{button} button is not enabled"
        assert result[button]["clicked"], f"{button} button was not clickable"

    assert result["toggle"]["displayed"], "Toggle button is not displayed"
    assert result["toggle"]["enabled"], "Toggle button is not enabled"

    assert result["toggle"]["initial_state"] == "OFF", \
        f"Unexpected initial toggle state: {result['toggle']['initial_state']}"

    assert result["toggle"]["switched_on"], \
        f"Toggle did not switch to ON: {result['toggle']['state_after_first_click']}"

    assert result["toggle"]["switched_off"], \
        f"Toggle did not switch back to OFF: {result['toggle']['state_after_second_click']}"


@pytest.mark.views
@pytest.mark.chronometer
def test_chronometer_flow(driver):
    views = ViewsSection(driver)

    logger.info("Verifying Chronometer start, stop, reset and format string behaviour")

    result = views.validate_chronometer_flow()

    assert result["screen_displayed"], "Chronometer screen is not displayed"
    assert result["title"] == "Views/Chronometer", f"Unexpected title: {result['title']}"
    assert result["chronometer_displayed"], "Chronometer text is not displayed"
    assert result["initial_value"], "Chronometer initial value is empty"

    for name in ("start", "stop", "reset", "set_format_string", "clear_format_string"):
        assert result[f"{name}_displayed"], f"{name} button is not visible"
        assert result[f"{name}_enabled"], f"{name} button is not enabled"

    assert result["timer_started"], \
        f"Chronometer did not start counting: {result['value_before_start']} -> {result['value_after_2s']}"

    assert result["timer_incrementing"], \
        f"Chronometer stopped incrementing: {result['value_after_2s']} -> {result['value_after_5s']}"

    assert result["timer_stopped"], \
        f"Chronometer kept counting after Stop: {result['value_at_stop']} -> {result['value_after_stop_wait']}"

    assert result["reset_to_initial"], \
        f"Chronometer did not reset to {result['initial_value']}, got {result['value_after_reset']}"

    assert result["reset_node_at_zero"], "Chronometer is not showing 0 seconds after Reset"

    assert result["custom_format_applied"], \
        f"Format string was not applied, still showing {result['formatted_idle']}"

    assert result["formatted_value_updating"], \
        f"Formatted Chronometer did not count: {result['formatted_idle']} -> {result['formatted_running']}"

    assert result["format_retained_while_running"], "Format string was lost while the Chronometer was running"

    assert result["formatted_timer_stopped"], \
        f"Formatted Chronometer kept counting after Stop: " \
        f"{result['formatted_at_stop']} -> {result['formatted_after_stop_wait']}"

    assert result["custom_format_removed"], \
        f"Format string was not removed, still showing {result['cleared_value']}"

    assert result["is_plain_time_format"], \
        f"Chronometer did not return to the default MM:SS format, got {result['cleared_value']}"


SAMPLE_TEXT = "Android Appium Test"

EXPECTED_THEMES = [
    "1. Light Theme",
    "2. Dark Theme",
    "3. Holo Light Theme",
    "4. Holo Dark Theme",
    "5. Custom Theme",
    "6. Holo or Old Theme"
]

@pytest.mark.regression
@pytest.mark.controls
def test_controls_all_themes_flow(driver):
    views = ViewsSection(driver)
    results = views.validate_all_controls_theme_flows(SAMPLE_TEXT)

    menu = results["menu"]
    session = results["session"]

    assert menu["menu_displayed"], "Controls menu was not displayed"
    assert menu["all_options_visible"], (
        f"Missing theme options: "
        f"{[option for option, visible in menu['options_visible'].items() if not visible]}"
    )

    assert set(results["themes"]) == set(EXPECTED_THEMES), (
        f"Themes not validated: {sorted(set(EXPECTED_THEMES) - set(results['themes']))}"
    )

    for theme_name in EXPECTED_THEMES:
        theme = results["themes"][theme_name]
        screen = theme["screen"]
        controls = theme["controls"]
        interactions = theme["interactions"]

        assert screen["screen_loaded"], f"[{theme_name}] screen did not load"
        assert screen["title_displayed"], f"[{theme_name}] title not displayed"
        assert screen["title_matches_theme"], (
            f"[{theme_name}] title mismatch: got '{screen['title']}'"
        )

        assert theme["all_controls_displayed"], (
            f"[{theme_name}] controls not displayed: "
            f"{[name for name, state in controls.items() if not state['displayed']]}"
        )
        assert all(state["enabled"] for state in controls.values()), (
            f"[{theme_name}] controls not enabled: "
            f"{[name for name, state in controls.items() if not state['enabled']]}"
        )

        assert interactions["edit_text"]["updated"], (
            f"[{theme_name}] EditText mismatch: entered '{SAMPLE_TEXT}', "
            f"read '{interactions['edit_text']['value']}'"
        )

        for name in ["checkbox_1", "checkbox_2", "star"]:
            assert interactions[name]["updated"], (
                f"[{theme_name}] {name} state did not change: "
                f"{interactions[name]['state_before']} -> {interactions[name]['state_after']}"
            )

        radios = interactions["radio_buttons"]
        assert radios["option_count"] > 0, f"[{theme_name}] no radio buttons found"
        assert radios["all_selectable"], (
            f"[{theme_name}] radio options not selectable: "
            f"{[radio['option'] for radio in radios['options'] if not radio['selected']]}"
        )
        assert radios["single_selection_enforced"], (
            f"[{theme_name}] more than one radio button stayed selected"
        )

        for name in ["toggle_1", "toggle_2"]:
            assert interactions[name]["switched_on"], (
                f"[{theme_name}] {name} did not switch ON: "
                f"{interactions[name]['initial_state']} -> {interactions[name]['state_after_first_click']}"
            )
            assert interactions[name]["switched_off"], (
                f"[{theme_name}] {name} did not switch OFF: "
                f"{interactions[name]['state_after_first_click']} -> "
                f"{interactions[name]['state_after_second_click']}"
            )

        spinner = interactions["spinner"]
        assert spinner["option_count"] > 0, f"[{theme_name}] spinner opened with no options"
        assert spinner["options_checked"] == spinner["option_count"], (
            f"[{theme_name}] only checked {spinner['options_checked']} of "
            f"{spinner['option_count']} spinner options"
        )
        assert spinner["all_options_selectable"], (
            f"[{theme_name}] spinner options that did not apply: {spinner['failed_options']}"
        )
        assert spinner["updated"], (
            f"[{theme_name}] spinner selection not applied: "
            f"selected '{spinner['selected_option']}', shows '{spinner['value_after']}'"
        )

        save_button = interactions["save_button"]
        assert save_button["clicked"], (
            f"[{theme_name}] save not clicked (displayed={save_button['displayed']}, "
            f"enabled={save_button['enabled']})"
        )
        assert save_button["screen_intact_after_click"], f"[{theme_name}] screen broke after Save"

        # --- Per-theme aggregate ---
        assert theme["all_controls_updated"], f"[{theme_name}] one or more controls did not update"
        assert not theme["error_dialog_displayed"], f"[{theme_name}] error dialog appeared"
        assert theme["returned_to_menu"], f"[{theme_name}] back press did not return to Controls menu"

    assert session["menu_displayed_after_theme"], "Controls menu not displayed after back press"
    assert session["no_crash_or_anr"], (
        f"App unhealthy: responsive={session['app_responsive']}, "
        f"error_dialog={session['error_dialog_displayed']}"
    )
    assert not session["themes_failed"], f"Themes that failed validation: {session['themes_failed']}"
    assert session["themes_validated"] == len(EXPECTED_THEMES), (
        f"Expected {len(EXPECTED_THEMES)} themes validated, got {session['themes_validated']}"
    )


@pytest.mark.views
@pytest.mark.date_widgets
def test_drag_clock_from_9_to_15(driver):
    views = ViewsSection(driver)

    logger.info("Verifying user can drag clock hand from 9 to 15 in Date Widgets Inline view")

    result = views.navigate_to_date_widgets()

    assert result is True, "Failed to drag clock hand from 9 to 15"


@pytest.mark.views
@pytest.mark.drag_and_drop
def test_drag_and_drop(driver):
    views = ViewsSection(driver)

    logger.info("Verifying user can perform drag and drop action")

    result = views.navigate_to_drag_and_drop()

    assert result == "Dropped!", f"Unexpected drag and drop result text: {result}"


@pytest.mark.views
@pytest.mark.expandable_lists
def test_long_press_arnold_and_select_sample_action(driver):
    views = ViewsSection(driver)

    logger.info("Navigating to Expandable Lists and long pressing Arnold")

    result = views.navigate_to_expandable_lists()

    assert result is True, "Sample menu was not displayed after long pressing Arnold"

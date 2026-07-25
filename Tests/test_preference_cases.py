import pytest

from Pages.Preference_Section import PreferenceSection
from utils.logger import get_logger

logger = get_logger("TestPreferenceSection")

@pytest.mark.preference
@pytest.mark.preference_dependencies
def test_navigate_to_preference(driver):

    preference_section = PreferenceSection(driver)

    logger.info("Navigating to Preference Dependencies and setting WiFi name")

    wifi_name = preference_section.navigate_to_preference()

    assert wifi_name == "TestWifi"
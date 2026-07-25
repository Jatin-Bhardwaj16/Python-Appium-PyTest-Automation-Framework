from Pages.Android_BasePage import AndroidBasePage
from Locators.Preference_Locators import PreferenceLocators
from appium.webdriver.common.appiumby import AppiumBy


class PreferenceSection(AndroidBasePage):

    def navigate_to_preference(self):

        self.click(PreferenceLocators.PREFERENCE_LOCATOR)
        self.click(PreferenceLocators.PREFERENCE_DEPENDENCIES_LOCATOR)
        self.click(PreferenceLocators.PREFERENCE_WIFI_CHECKBOX_LOCATOR)
        self.click(PreferenceLocators.PREFERENCE_WIFI_SETTINGS_LOCATOR)

        self.clear_and_enter_text(PreferenceLocators.PREFERENCE_WIFI_EDIT_LOCATOR, "TestWifi")

        wifi_name = self.get_text(PreferenceLocators.PREFERENCE_WIFI_EDIT_LOCATOR)

        self.click(PreferenceLocators.PREFERENCE_OK_BUTTON_LOCATOR)

        return wifi_name
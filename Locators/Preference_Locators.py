from appium.webdriver.common.appiumby import AppiumBy

class PreferenceLocators:

    PREFERENCE_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Preference")
    
    PREFERENCE_DEPENDENCIES_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "3. Preference dependencies")

    PREFERENCE_WIFI_CHECKBOX_LOCATOR = (AppiumBy.ID, "android:id/checkbox")

    PREFERENCE_WIFI_SETTINGS_LOCATOR = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list']/android.widget.LinearLayout[2]/android.widget.RelativeLayout")

    PREFERENCE_WIFI_EDIT_LOCATOR = (AppiumBy.ID, "android:id/edit")

    PREFERENCE_OK_BUTTON_LOCATOR = (AppiumBy.ID, "android:id/button1")
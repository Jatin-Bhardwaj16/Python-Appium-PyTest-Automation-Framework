from appium.webdriver.common.appiumby import AppiumBy


class HomePageLocators:

    HOME_TITLE_LOCATOR = (AppiumBy.XPATH, '//android.widget.TextView[@text="API Demos"]')

    PAGE_TITLE_LOCATOR = (AppiumBy.ID, "android:id/action_bar_title")

    ALL_MENU_ITEMS_LOCATOR = (AppiumBy.XPATH, "//android.widget.TextView[@resource-id='android:id/text1']")

    NOTIFICATIONS_PANEL_LOCATOR = (AppiumBy.ID, "com.android.systemui:id/notification_panel")

    BRIGHTNESS_SLIDER_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Display brightness")

    BRIGHTNESS_SEEKBAR_LOCATOR = (AppiumBy.ID, "com.android.systemui:id/slider")




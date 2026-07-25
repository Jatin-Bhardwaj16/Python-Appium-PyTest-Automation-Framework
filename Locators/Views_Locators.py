from appium.webdriver.common.appiumby import AppiumBy

class ViewsLocators:

    VIEWS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Views")

    VIEWS_LIST_LOCATOR = (AppiumBy.ID, "android:id/list")
    VIEWS_LIST_ITEMS_LOCATOR = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list']/android.widget.TextView")

    ANIMATION_LOCATOR = (AppiumBy.XPATH, "//android.widget.TextView[@content-desc='Animation']")

    TRANSITION_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "3D Transition")
    TRANSITION_LOCATOR_OPTIONS = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list']/android.widget.TextView")
    TRANSITION_PICTURES_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/picture")

    INTERPOLATORS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Interpolators")
    INTERPOLATORS_SPINNER_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/spinner")
    INTERPOLATORS_LOCATOR_OPTIONS = (AppiumBy.XPATH, "//android.widget.ListView/android.widget.CheckedTextView")
    INTERPOLATORS_PICTURES_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Interpolators")

    PUSH_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Push")
    PUSH_SPINNER_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/spinner")
    PUSH_LOCATOR_OPTIONS = (AppiumBy.XPATH, "//android.widget.ListView/android.widget.CheckedTextView")
    PUSH_PICTURES_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Freedom")

    SHAKE_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Shake")
    SHAKE_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/pw")
    SHAKE_LOGIN_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Login")

    AUTO_COMPLETE_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Auto Complete")
    AUTO_COMPLETE_LIST_LOCATOR = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list']/android.widget.TextView")
    
    SCREEN_TOP_LOCATOR =  (AppiumBy.ACCESSIBILITY_ID, "1. Screen Top")
    SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    SCREEN_TOP_FOCUS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Give me Focus")

    SCREEN_BOTTOM_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "2. Screen Bottom")
    SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    SCREEN_BOTTOM_FOCUS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Give me Focus")

    SCREEN_SCROLL_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "3. Scroll")
    SCREEN_SCROLL_COUNTRY_TEXTBOX1_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    SCREEN_SCROLL_COUNTRY_TEXTBOX2_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit2")

    CONTACTS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "4. Contacts")
    CONTACTS_NAME_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")

    CONTACTS_WITH_HINT_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "5. Contacts with Hint")
    CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")

    MULTIPLE_ITEMS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "6. Multiple items")
    MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    MULTIPLE_ITEMS_FOCUS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Give me Focus")

    DATE_WIDGETS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Date Widgets")

    INLINE_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "2. Inline")

    CLOCK_DIAL_LOCATOR = (AppiumBy.CLASS_NAME, "android.widget.RadialTimePickerView")

    DRAG_AND_DROP_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Drag and Drop")

    DRAG_DOT_1_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/drag_dot_1")
    DRAG_DOT_2_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/drag_dot_2")
    DRAG_DOT_3_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/drag_dot_3")

    DRAG_RESULT_TEXT_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/drag_result_text")

    EXPANDABLE_LISTS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Expandable Lists")

    CUSTOM_ADAPTER_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "1. Custom Adapter")
    PEOPLE_NAMES_LOCATOR = (AppiumBy.XPATH, "//android.widget.TextView[@text='People Names']")
    ARNOLD_NAME_LOCATOR = (AppiumBy.XPATH, "//android.widget.TextView[@text='Arnold']")
    SAMPLE_MENU_LOCATOR = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Sample menu")')
    SAMPLE_ACTION_LOCATOR = (AppiumBy.ANDROID_UIAUTOMATOR,'new UiSelector().text("Sample action")')

    


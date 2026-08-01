from appium.webdriver.common.appiumby import AppiumBy

class ViewsLocators:

    VIEWS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Views")

    VIEWS_LIST_LOCATOR = (AppiumBy.ID, "android:id/list")
    VIEWS_LIST_ITEMS_LOCATOR = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list']/android.widget.TextView")
    SCROLLABLE_CONTAINER_LOCATOR = (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/list' and @scrollable='true']")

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

    BUTTONS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Buttons")

    NORMAL_BUTTON_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Normal")
    SMALL_BUTTON_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Small")
    TOGGLE_BUTTON_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Toggle")

    CHRONOMETER_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Chronometer")

    CHRONOMETER_TITLE_LOCATOR = (AppiumBy.XPATH, "//android.widget.TextView[@text='Views/Chronometer']")
    CHRONOMETER_VALUE_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/chronometer")
    CHRONOMETER_TIME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "0 seconds")
    CHRONOMETER_START_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Start")
    CHRONOMETER_STOP_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Stop")
    CHRONOMETER_RESET_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Reset")
    CHRONOMETER_SET_FORMAT_STRING_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Set format string")
    CHRONOMETER_CLEAR_FORMAT_STRING_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Clear format string")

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

    CONTROLS_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Controls")

    LIGHT_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "1. Light Theme")
    DARK_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "2. Dark Theme")
    HOLO_LIGHT_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "3. Holo Light Theme")
    HOLO_DARK_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "4. Holo Dark Theme")
    CUSTOM_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "5. Custom Theme")
    HOLO_OR_OLD_THEME_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "6. Holo or Old Theme")

    CONTROLS_TITLE_CANDIDATE_LOCATORS = (
        (AppiumBy.ID, "android:id/title"),
        (AppiumBy.ID, "android:id/action_bar_title"),
        (AppiumBy.XPATH, "//android.widget.TextView[starts-with(@text, 'Views/Controls/')]"))
    CONTROLS_EDIT_TEXT_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/edit")
    CONTROLS_CHECKBOX_1_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Checkbox 1")
    CONTROLS_CHECKBOX_2_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Checkbox 2")
    CONTROLS_RADIO_BUTTON_1_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "RadioButton 1")
    CONTROLS_RADIO_BUTTON_2_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "RadioButton 2")
    CONTROLS_STAR_LOCATOR = (AppiumBy.ACCESSIBILITY_ID, "Star")
    CONTROLS_TOGGLE_1_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/toggle1")
    CONTROLS_TOGGLE_2_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/toggle2")
    CONTROLS_SPINNER_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/spinner1")
    CONTROLS_SPINNER_SELECTED_TEXT_LOCATOR = (AppiumBy.ID, "android:id/text1")
    CONTROLS_SPINNER_OPTIONS_CANDIDATE_LOCATORS = (
        (AppiumBy.XPATH, "//android.widget.ListView[@resource-id='android:id/select_dialog_listview']/android.widget.CheckedTextView"),
        (AppiumBy.XPATH, "//android.widget.ListView/android.widget.CheckedTextView"),
        (AppiumBy.CLASS_NAME, "android.widget.CheckedTextView"))
    CONTROLS_SAVE_BUTTON_LOCATOR = (AppiumBy.ID, "io.appium.android.apis:id/button")
    CONTROLS_ERROR_DIALOG_LOCATOR = (AppiumBy.XPATH, "//*[@resource-id='android:id/alertTitle' or @resource-id='android:id/aerr_close']")



    


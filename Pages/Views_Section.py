from Pages.Android_BasePage import AndroidBasePage
from Locators.HomePage_Locators import HomePageLocators
from Locators.Views_Locators import ViewsLocators


class ViewsSection(AndroidBasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def validate_views_navigation_flow(self):
        self.logger.info("Validating Views navigation flow")

        self.click(ViewsLocators.VIEWS_LOCATOR)

        title = None
        if self.is_element_visible(HomePageLocators.HOME_TITLE_LOCATOR):
            title = self.get_text(HomePageLocators.HOME_TITLE_LOCATOR)

        self.press_back()
        self.click(ViewsLocators.VIEWS_LOCATOR)

        page_loaded = self.is_element_visible(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR)

        menu_items = []
        for element in self.find_visible_elements(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR):
            menu_items.append(element.text)

        self.scroll_to_end()
        self.scroll_to_beginning()

        return {
            "title": title,
            "page_loaded": page_loaded,
            "menu_items": menu_items,
            "menu_count": len(menu_items)
        }

    def validate_all_animation_navigation_flow(self):
        self.logger.info("Validating Animation navigation flow")

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.ANIMATION_LOCATOR)

        self.logger.info("Navigating to Transition section")
        self.click(ViewsLocators.TRANSITION_LOCATOR)

        transition_results = []
        total = len(self.find_visible_elements(ViewsLocators.TRANSITION_LOCATOR_OPTIONS))

        for i in range(total):
            options = self.find_visible_elements(ViewsLocators.TRANSITION_LOCATOR_OPTIONS)
            option_name = options[i].text
            self.logger.info(f"Opening: {option_name}")

            options[i].click()
            self.sleep(2)

            is_visible = self.is_element_visible(ViewsLocators.TRANSITION_PICTURES_LOCATOR)
            transition_results.append({"option": option_name, "status": "Passed" if is_visible else "Failed"})

            self.click(ViewsLocators.TRANSITION_PICTURES_LOCATOR)

        self.press_back()

        spinner_sections = [
            ("Interpolators", ViewsLocators.INTERPOLATORS_LOCATOR, ViewsLocators.INTERPOLATORS_SPINNER_LOCATOR,
             ViewsLocators.INTERPOLATORS_LOCATOR_OPTIONS, ViewsLocators.INTERPOLATORS_PICTURES_LOCATOR),
            ("Push", ViewsLocators.PUSH_LOCATOR, ViewsLocators.PUSH_SPINNER_LOCATOR,
             ViewsLocators.PUSH_LOCATOR_OPTIONS, ViewsLocators.PUSH_PICTURES_LOCATOR)
        ]

        spinner_results = {}

        for section, section_locator, spinner_locator, options_locator, picture_locator in spinner_sections:
            self.logger.info(f"Navigating to {section} section")
            self.click(section_locator)

            section_results = []

            self.click(spinner_locator)
            self.sleep(1)

            total = len(self.find_visible_elements(options_locator))

            for i in range(total):
                options = self.find_visible_elements(options_locator)
                option_name = options[i].text
                self.logger.info(f"Opening: {option_name}")

                options[i].click()
                self.sleep(2)

                is_visible = self.is_element_visible(picture_locator)
                section_results.append({"option": option_name, "status": "Passed" if is_visible else "Failed"})

                if i < total - 1:
                    self.click(spinner_locator)
                    self.sleep(1)

            spinner_results[section] = section_results
            self.press_back()

        self.logger.info("Navigating to Shake section")
        self.click(ViewsLocators.SHAKE_LOCATOR)

        self.enter_text(ViewsLocators.SHAKE_TEXTBOX_LOCATOR, "TestPassword")
        self.click(ViewsLocators.SHAKE_LOGIN_LOCATOR)

        value = self.get_attribute(ViewsLocators.SHAKE_TEXTBOX_LOCATOR, "text")

        return transition_results, spinner_results["Interpolators"], spinner_results["Push"], value

    def validate_all_auto_complete_flows(self, top, bottom, scroll_c, contacts, contacts_hint, multi, invalid_text):
        self.logger.info("Running ALL Auto Complete flows in one session")

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.AUTO_COMPLETE_LOCATOR)

        results = {"screen_top": {}, "screen_bottom": {},
                   "scroll": {"textbox1": {}, "textbox2": {}},
                   "contacts": {}, "contacts_hint": {}, "multiple": {}}

        self.logger.info("Validating Screen Top")
        self.click(ViewsLocators.SCREEN_TOP_LOCATOR)

        for c in top:
            self.click(ViewsLocators.SCREEN_TOP_FOCUS_LOCATOR)
            self.clear_text(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR)

            for ch in c[:3].lower():
                if "a" <= ch <= "z":
                    self.press_keycode(29 + (ord(ch) - ord("a")))
            self.sleep(1)

            b = self.get_element_bounds(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] + 60)
            self.sleep(1)

            v = (self.get_attribute(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[top] {c} -> {v}")
            results["screen_top"][c] = {"value": v, "selected": v.lower() == c.lower()}

        self.click(ViewsLocators.SCREEN_TOP_FOCUS_LOCATOR)
        self.clear_text(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR)
        self.enter_text(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR, invalid_text)
        self.sleep(1)

        inv = (self.get_attribute(ViewsLocators.SCREEN_TOP_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

        results["screen_top"]["invalid_value"] = inv
        results["screen_top"]["invalid_preserved"] = inv == invalid_text

        self.hide_keyboard()
        self.press_back()
        self.sleep(1)

        self.logger.info("Validating Screen Bottom")
        row_y = {"Cambodia": 1114, "Cameroon": 1282, "Canada": 1448}
        self.click(ViewsLocators.SCREEN_BOTTOM_LOCATOR)

        for c in bottom:
            self.click(ViewsLocators.SCREEN_BOTTOM_FOCUS_LOCATOR)
            self.clear_text(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR)
            self.click(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR)
            self.sleep(0.5)

            for ch in c[:2].lower():
                if "a" <= ch <= "z":
                    self.press_keycode(29 + (ord(ch) - ord("a")))
            self.sleep(1)

            typed = (self.get_attribute(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[bottom] typed = {typed}")
            self.tap_by_coordinates(609, row_y[c])
            self.sleep(1)

            v = (self.get_attribute(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[bottom] {c} -> {v}")
            results["screen_bottom"][c] = {"value": v, "selected": v.lower() == c.lower()}

        self.click(ViewsLocators.SCREEN_BOTTOM_FOCUS_LOCATOR)
        self.clear_text(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR)
        self.enter_text(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR, invalid_text)
        self.sleep(1)

        inv = (self.get_attribute(ViewsLocators.SCREEN_BOTTOM_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

        results["screen_bottom"]["invalid_value"] = inv
        results["screen_bottom"]["invalid_preserved"] = inv == invalid_text

        self.hide_keyboard()
        self.press_back()
        self.sleep(1)

        self.logger.info("Validating Scroll")
        self.click(ViewsLocators.SCREEN_SCROLL_LOCATOR)
        self.scroll_to_end()

        scroll_boxes = [
            ("textbox1", ViewsLocators.SCREEN_SCROLL_COUNTRY_TEXTBOX1_LOCATOR),
            ("textbox2", ViewsLocators.SCREEN_SCROLL_COUNTRY_TEXTBOX2_LOCATOR)
        ]

        for key, locator in scroll_boxes:
            for c in scroll_c:
                self.hide_keyboard()
                self.sleep(0.5)
                self.clear_text(locator)

                b = self.get_element_bounds(locator)
                self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] // 2)
                self.sleep(0.5)

                for ch in c[:3].lower():
                    if "a" <= ch <= "z":
                        self.press_keycode(29 + (ord(ch) - ord("a")))
                self.sleep(1)

                b = self.get_element_bounds(locator)
                self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] - 70)
                self.sleep(1)

                v = (self.get_attribute(locator, "text") or "").strip()

                self.logger.info(f"[scroll {key}] {c} -> {v}")
                results["scroll"][key][c] = {"value": v, "selected": v.lower() == c.lower()}

            self.hide_keyboard()
            self.sleep(0.5)

            self.clear_text(locator)
            self.enter_text(locator, invalid_text)
            self.sleep(1)

            inv = (self.get_attribute(locator, "text") or "").strip()

            results["scroll"][key]["invalid_value"] = inv
            results["scroll"][key]["invalid_preserved"] = inv == invalid_text

        self.hide_keyboard()
        self.press_back()
        self.sleep(1)

        self.logger.info("Validating Contacts")
        self.click(ViewsLocators.CONTACTS_LOCATOR)

        for name in contacts:
            self.hide_keyboard()
            self.sleep(0.5)
            self.clear_text(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR)

            b = self.get_element_bounds(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] // 2)
            self.sleep(0.5)

            for ch in name[:3].lower():
                if "a" <= ch <= "z":
                    self.press_keycode(29 + (ord(ch) - ord("a")))
            self.sleep(1)

            b = self.get_element_bounds(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] + 60)
            self.sleep(1)

            v = (self.get_attribute(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[contacts] {name} -> {v}")
            results["contacts"][name] = {"value": v, "selected": v.lower() == name.lower()}

        self.hide_keyboard()
        self.sleep(0.5)

        self.clear_text(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR)
        self.enter_text(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR, invalid_text)
        self.sleep(1)

        inv = (self.get_attribute(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR, "text") or "").strip()

        results["contacts"]["invalid_value"] = inv
        results["contacts"]["invalid_preserved"] = inv == invalid_text

        self.hide_keyboard()
        self.press_back()
        self.sleep(1)

        self.logger.info("Validating Contacts with Hint")
        self.click(ViewsLocators.CONTACTS_WITH_HINT_LOCATOR)

        for name in contacts_hint:
            expected = name.lstrip("*").strip()

            self.hide_keyboard()
            self.sleep(0.5)
            self.clear_text(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR)

            b = self.get_element_bounds(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] // 2)
            self.sleep(0.5)

            for ch in name[:3].lower():
                if ch == "*":
                    self.press_keycode(17)
                elif "a" <= ch <= "z":
                    self.press_keycode(29 + (ord(ch) - ord("a")))
                elif ch == " ":
                    self.press_keycode(62)
            self.sleep(1)

            b = self.get_element_bounds(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] + 60)
            self.sleep(1)

            v = (self.get_attribute(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[hint] {name} -> {v}")
            results["contacts_hint"][name] = {"value": v, "selected": v.lower() == expected.lower()}

        self.hide_keyboard()
        self.sleep(0.5)

        self.clear_text(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR)
        self.enter_text(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR, invalid_text)
        self.sleep(1)

        inv = (self.get_attribute(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR, "text") or "").strip()

        results["contacts_hint"]["invalid_value"] = inv
        results["contacts_hint"]["invalid_preserved"] = inv == invalid_text

        self.hide_keyboard()
        self.press_back()
        self.sleep(1)

        self.logger.info("Validating Multiple Items")
        self.click(ViewsLocators.MULTIPLE_ITEMS_LOCATOR)
        self.click(ViewsLocators.MULTIPLE_ITEMS_FOCUS_LOCATOR)

        for c in multi:
            for ch in c[:3].lower():
                if "a" <= ch <= "z":
                    self.press_keycode(29 + (ord(ch) - ord("a")))
            self.sleep(1)

            b = self.get_element_bounds(ViewsLocators.MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR)
            self.tap_by_coordinates(b["x"] + b["width"] // 2, b["y"] + b["height"] + 60)
            self.sleep(1)

            v = (self.get_attribute(ViewsLocators.MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

            self.logger.info(f"[multi] after {c} -> {v}")
            results["multiple"][c] = {"value": v, "selected": c.lower() in v.lower()}

        self.clear_text(ViewsLocators.MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR)
        self.sleep(0.5)
        self.enter_text(ViewsLocators.MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR, invalid_text)
        self.sleep(1)

        inv = (self.get_attribute(ViewsLocators.MULTIPLE_ITEMS_COUNTRY_TEXTBOX_LOCATOR, "text") or "").strip()

        results["multiple"]["invalid_value"] = inv
        results["multiple"]["invalid_preserved"] = inv == invalid_text

        return results

    def validate_all_buttons_flow(self):
        self.logger.info("Validating Buttons flow")

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.BUTTONS_LOCATOR)

        results = {"normal": {}, "small": {}, "toggle": {}}

        buttons = [
            ("normal", ViewsLocators.NORMAL_BUTTON_LOCATOR),
            ("small", ViewsLocators.SMALL_BUTTON_LOCATOR)
        ]

        for name, locator in buttons:
            self.logger.info(f"Validating {name} button")

            displayed = self.is_element_visible(locator)
            enabled = (self.get_attribute(locator, "enabled") or "").lower() == "true"

            clicked = False
            if displayed and enabled:
                self.click(locator)
                self.sleep(1)
                clicked = True

            self.logger.info(f"[{name}] displayed={displayed} enabled={enabled} clicked={clicked}")
            results[name] = {"displayed": displayed, "enabled": enabled, "clicked": clicked}

        self.logger.info("Validating Toggle button")

        displayed = self.is_element_visible(ViewsLocators.TOGGLE_BUTTON_LOCATOR)
        enabled = (self.get_attribute(ViewsLocators.TOGGLE_BUTTON_LOCATOR, "enabled") or "").lower() == "true"

        initial_state = (self.get_text(ViewsLocators.TOGGLE_BUTTON_LOCATOR) or "").strip().upper()
        self.logger.info(f"[toggle] initial state -> {initial_state}")

        self.click(ViewsLocators.TOGGLE_BUTTON_LOCATOR)
        self.sleep(1)

        state_after_first_click = (self.get_text(ViewsLocators.TOGGLE_BUTTON_LOCATOR) or "").strip().upper()
        self.logger.info(f"[toggle] after 1st click -> {state_after_first_click}")

        self.click(ViewsLocators.TOGGLE_BUTTON_LOCATOR)
        self.sleep(1)

        state_after_second_click = (self.get_text(ViewsLocators.TOGGLE_BUTTON_LOCATOR) or "").strip().upper()
        self.logger.info(f"[toggle] after 2nd click -> {state_after_second_click}")

        results["toggle"] = {
            "displayed": displayed,
            "enabled": enabled,
            "initial_state": initial_state,
            "state_after_first_click": state_after_first_click,
            "state_after_second_click": state_after_second_click,
            "switched_on": state_after_first_click == "ON",
            "switched_off": state_after_second_click == "OFF"
        }

        return results

    def validate_chronometer_flow(self):
        self.logger.info("Validating Chronometer flow")

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.CHRONOMETER_LOCATOR)

        results = {"screen": {}, "controls": {}, "timer": {}, "format": {}}

        title_displayed = self.is_element_visible(ViewsLocators.CHRONOMETER_TITLE_LOCATOR)

        title = None
        if title_displayed:
            title = self.get_text(ViewsLocators.CHRONOMETER_TITLE_LOCATOR)

        chronometer_displayed = self.is_element_visible(ViewsLocators.CHRONOMETER_VALUE_LOCATOR)
        initial_value = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        initial_is_default_format = ":" in initial_value and initial_value.replace(":", "").isdigit()

        self.logger.info(f"[screen] title={title} displayed={chronometer_displayed} initial={initial_value}")

        results["screen"] = {
            "title_displayed": title_displayed,
            "title": title,
            "chronometer_displayed": chronometer_displayed,
            "initial_value": initial_value,
            "initial_is_default_format": initial_is_default_format
        }

        controls = [
            ("start", ViewsLocators.CHRONOMETER_START_LOCATOR),
            ("stop", ViewsLocators.CHRONOMETER_STOP_LOCATOR),
            ("reset", ViewsLocators.CHRONOMETER_RESET_LOCATOR),
            ("set_format_string", ViewsLocators.CHRONOMETER_SET_FORMAT_STRING_LOCATOR),
            ("clear_format_string", ViewsLocators.CHRONOMETER_CLEAR_FORMAT_STRING_LOCATOR)
        ]

        for name, locator in controls:
            displayed = self.is_element_visible(locator)
            enabled = (self.get_attribute(locator, "enabled") or "").lower() == "true"

            self.logger.info(f"[controls] {name} displayed={displayed} enabled={enabled}")
            results["controls"][name] = {"displayed": displayed, "enabled": enabled}

        value_before_start = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()

        self.click(ViewsLocators.CHRONOMETER_START_LOCATOR)
        self.sleep(2)

        value_after_2s = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        timer_started = value_after_2s != value_before_start

        self.sleep(3)

        value_after_5s = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        timer_incrementing = value_after_5s != value_after_2s

        self.logger.info(f"[timer] start {value_before_start} -> {value_after_2s} -> {value_after_5s}")

        self.click(ViewsLocators.CHRONOMETER_STOP_LOCATOR)

        value_at_stop = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        self.sleep(3)
        value_after_stop_wait = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        timer_stopped = value_at_stop == value_after_stop_wait

        self.logger.info(f"[timer] stop {value_at_stop} -> {value_after_stop_wait} stopped={timer_stopped}")

        self.click(ViewsLocators.CHRONOMETER_RESET_LOCATOR)
        self.sleep(1)

        value_after_reset = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        reset_to_initial = value_after_reset == initial_value
        reset_node_at_zero = self.is_element_visible(ViewsLocators.CHRONOMETER_TIME_LOCATOR)

        self.logger.info(f"[timer] reset -> {value_after_reset} matches_initial={reset_to_initial}")

        results["timer"] = {
            "value_before_start": value_before_start,
            "value_after_2s": value_after_2s,
            "value_after_5s": value_after_5s,
            "timer_started": timer_started,
            "timer_incrementing": timer_incrementing,
            "value_at_stop": value_at_stop,
            "value_after_stop_wait": value_after_stop_wait,
            "timer_stopped": timer_stopped,
            "value_after_reset": value_after_reset,
            "reset_to_initial": reset_to_initial,
            "reset_node_at_zero": reset_node_at_zero
        }

        self.click(ViewsLocators.CHRONOMETER_SET_FORMAT_STRING_LOCATOR)
        self.sleep(1)

        formatted_idle = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        custom_format_applied = not formatted_idle.replace(":", "").isdigit()

        self.logger.info(f"[format] set -> {formatted_idle} applied={custom_format_applied}")

        self.click(ViewsLocators.CHRONOMETER_START_LOCATOR)
        self.sleep(3)

        formatted_running = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        format_retained_while_running = not formatted_running.replace(":", "").isdigit()
        formatted_value_updating = formatted_running != formatted_idle

        self.logger.info(f"[format] running -> {formatted_running} retained={format_retained_while_running}")

        self.click(ViewsLocators.CHRONOMETER_STOP_LOCATOR)

        formatted_at_stop = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        self.sleep(3)
        formatted_after_stop_wait = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()
        formatted_timer_stopped = formatted_at_stop == formatted_after_stop_wait

        self.logger.info(f"[format] stop {formatted_at_stop} -> {formatted_after_stop_wait}")

        self.click(ViewsLocators.CHRONOMETER_CLEAR_FORMAT_STRING_LOCATOR)
        self.sleep(1)

        self.click(ViewsLocators.CHRONOMETER_START_LOCATOR)
        self.sleep(2)

        cleared_value = (self.get_text(ViewsLocators.CHRONOMETER_VALUE_LOCATOR) or "").strip()

        self.click(ViewsLocators.CHRONOMETER_STOP_LOCATOR)

        is_plain_time_format = ":" in cleared_value and cleared_value.replace(":", "").isdigit()
        custom_format_removed = cleared_value != formatted_after_stop_wait and is_plain_time_format

        results["format"] = {
            "formatted_idle": formatted_idle,
            "custom_format_applied": custom_format_applied,
            "formatted_running": formatted_running,
            "format_retained_while_running": format_retained_while_running,
            "formatted_value_updating": formatted_value_updating,
            "formatted_at_stop": formatted_at_stop,
            "formatted_after_stop_wait": formatted_after_stop_wait,
            "formatted_timer_stopped": formatted_timer_stopped,
            "cleared_value": cleared_value,
            "custom_format_removed": custom_format_removed,
            "is_plain_time_format": is_plain_time_format
        }

        results["screen_displayed"] = title_displayed

        for name in results["controls"]:
            results[name + "_displayed"] = results["controls"][name]["displayed"]
            results[name + "_enabled"] = results["controls"][name]["enabled"]

        results.update(results["screen"])
        results.update(results["timer"])
        results.update(results["format"])

        return results


    def validate_all_controls_theme_flows(self, sample_text):
        self.logger.info("Validating Controls flow across all six theme screens")

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.CONTROLS_LOCATOR)

        results = {"menu": {}, "themes": {}, "session": {}}

        menu_displayed = self.is_element_visible(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR)

        menu_items = []
        for element in self.find_visible_elements(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR):
            menu_items.append(element.text)

        expected_options = [
            "1. Light Theme",
            "2. Dark Theme",
            "3. Holo Light Theme",
            "4. Holo Dark Theme",
            "5. Custom Theme",
            "6. Holo or Old Theme"
        ]

        options_visible = {}
        for option in expected_options:
            options_visible[option] = option in menu_items

        self.logger.info(f"[menu] displayed={menu_displayed} items={menu_items}")

        results["menu"] = {
            "menu_displayed": menu_displayed,
            "menu_items": menu_items,
            "menu_count": len(menu_items),
            "options_visible": options_visible,
            "all_options_visible": all(options_visible.values())
        }

        controls_locators = {
            "title_candidates": ViewsLocators.CONTROLS_TITLE_CANDIDATE_LOCATORS,
            "edit_text": ViewsLocators.CONTROLS_EDIT_TEXT_LOCATOR,
            "checkbox_1": ViewsLocators.CONTROLS_CHECKBOX_1_LOCATOR,
            "checkbox_2": ViewsLocators.CONTROLS_CHECKBOX_2_LOCATOR,
            "radio_button1": ViewsLocators.CONTROLS_RADIO_BUTTON_1_LOCATOR,
            "radio_button2": ViewsLocators.CONTROLS_RADIO_BUTTON_2_LOCATOR,
            "star": ViewsLocators.CONTROLS_STAR_LOCATOR,
            "toggle_1": ViewsLocators.CONTROLS_TOGGLE_1_LOCATOR,
            "toggle_2": ViewsLocators.CONTROLS_TOGGLE_2_LOCATOR,
            "spinner": ViewsLocators.CONTROLS_SPINNER_LOCATOR,
            "spinner_text": ViewsLocators.CONTROLS_SPINNER_SELECTED_TEXT_LOCATOR,
            "spinner_options_candidates": ViewsLocators.CONTROLS_SPINNER_OPTIONS_CANDIDATE_LOCATORS,
            "save_button": ViewsLocators.CONTROLS_SAVE_BUTTON_LOCATOR
        }

        theme_screens = [
            ("1. Light Theme", ViewsLocators.LIGHT_THEME_LOCATOR),
            ("2. Dark Theme", ViewsLocators.DARK_THEME_LOCATOR),
            ("3. Holo Light Theme", ViewsLocators.HOLO_LIGHT_THEME_LOCATOR),
            ("4. Holo Dark Theme", ViewsLocators.HOLO_DARK_THEME_LOCATOR),
            ("5. Custom Theme", ViewsLocators.CUSTOM_THEME_LOCATOR),
            ("6. Holo or Old Theme", ViewsLocators.HOLO_OR_OLD_THEME_LOCATOR)
        ]

        for theme_name, entry_locator in theme_screens:
            self.logger.info(f"Opening: {theme_name}")

            locators = dict(controls_locators)
            locators["entry"] = entry_locator

            if not self.is_element_visible(entry_locator, timeout=2):
                self.logger.info(f"[{theme_name}] entry off-screen - scrolling to it")
                self.scroll_to_text(theme_name)

            self.click(locators["entry"])
            self.sleep(1)

            theme_results = {"screen": {}, "controls": {}, "interactions": {}}

            title_locator = self.resolve_locator(locators["title_candidates"])
            title_displayed = title_locator is not None

            title = None
            if title_displayed:
                self.logger.info(f"[{theme_name}][screen] title resolved via {title_locator}")
                title = self.get_text(title_locator)
            else:
                self.logger.error(
                    f"[{theme_name}][screen] no title matched any of "
                    f"{locators['title_candidates']}"
                )

            screen_loaded = self.is_element_visible(locators["edit_text"])

            self.logger.info(f"[{theme_name}][screen] title={title} loaded={screen_loaded}")

            theme_results["screen"] = {
                "title_displayed": title_displayed,
                "title": title,
                "title_matches_theme": bool(title) and theme_name in title,
                "screen_loaded": screen_loaded
            }

            controls = [
                ("edit_text", locators["edit_text"]),
                ("checkbox_1", locators["checkbox_1"]),
                ("checkbox_2", locators["checkbox_2"]),
                ("radio_button1", locators["radio_button1"]),
                ("radio_button2", locators["radio_button2"]),
                ("star", locators["star"]),
                ("toggle_1", locators["toggle_1"]),
                ("toggle_2", locators["toggle_2"]),
                ("spinner", locators["spinner"]),
                ("save_button", locators["save_button"])
            ]

            for name, locator in controls:
                displayed = self.is_element_visible(locator)
                enabled = (self.get_attribute(locator, "enabled") or "").lower() == "true"

                self.logger.info(f"[{theme_name}][controls] {name} displayed={displayed} enabled={enabled}")
                theme_results["controls"][name] = {"displayed": displayed, "enabled": enabled}

            theme_results["all_controls_displayed"] = all(
                control["displayed"] for control in theme_results["controls"].values()
            )

            self.logger.info(f"[{theme_name}] Entering text in EditText")

            self.clear_text(locators["edit_text"])
            self.enter_text(locators["edit_text"], sample_text)
            self.hide_keyboard()
            self.sleep(0.5)

            entered_value = (self.get_attribute(locators["edit_text"], "text") or "").strip()

            self.logger.info(f"[{theme_name}][edit_text] {sample_text} -> {entered_value}")

            theme_results["interactions"]["edit_text"] = {
                "entered_text": sample_text,
                "value": entered_value,
                "updated": entered_value == sample_text
            }

            checkables = [
                ("checkbox_1", locators["checkbox_1"]),
                ("checkbox_2", locators["checkbox_2"]),
                ("star", locators["star"])
            ]

            for name, locator in checkables:
                state_before = (self.get_attribute(locator, "checked") or "").lower()

                self.click(locator)
                self.sleep(0.5)

                state_after = (self.get_attribute(locator, "checked") or "").lower()

                self.logger.info(f"[{theme_name}][{name}] {state_before} -> {state_after}")

                theme_results["interactions"][name] = {
                    "state_before": state_before,
                    "state_after": state_after,
                    "updated": state_before != state_after
                }

            radio_results = []
            radio_locators = [locators["radio_button1"], locators["radio_button2"]]

            for locator in radio_locators:
                option_name = self.get_text(locator)

                self.click(locator)
                self.sleep(0.5)

                selected = (self.get_attribute(locator, "checked") or "").lower() == "true"

                self.logger.info(f"[{theme_name}][radio] {option_name} selected={selected}")
                radio_results.append({"option": option_name, "selected": selected})

            checked_count = 0
            for locator in radio_locators:
                if (self.get_attribute(locator, "checked") or "").lower() == "true":
                    checked_count += 1

            theme_results["interactions"]["radio_buttons"] = {
                "options": radio_results,
                "option_count": len(radio_results),
                "all_selectable": all(radio["selected"] for radio in radio_results),
                "single_selection_enforced": checked_count == 1
            }

            for name in ["toggle_1", "toggle_2"]:
                locator = locators[name]

                initial_state = (self.get_text(locator) or "").strip().upper()

                self.click(locator)
                self.sleep(0.5)
                state_after_first_click = (self.get_text(locator) or "").strip().upper()

                self.click(locator)
                self.sleep(0.5)
                state_after_second_click = (self.get_text(locator) or "").strip().upper()

                self.logger.info(
                    f"[{theme_name}][{name}] {initial_state} -> {state_after_first_click} -> {state_after_second_click}"
                )

                theme_results["interactions"][name] = {
                    "initial_state": initial_state,
                    "state_after_first_click": state_after_first_click,
                    "state_after_second_click": state_after_second_click,
                    "switched_on": state_after_first_click == "ON",
                    "switched_off": state_after_second_click == "OFF"
                }

            value_before = (self.get_text(locators["spinner_text"]) or "").strip()

            self.click(locators["spinner"])
            self.sleep(1)

            options_locator = self.resolve_locator(locators["spinner_options_candidates"])

            if options_locator is None:
                raise AssertionError(
                    f"[{theme_name}] spinner popup did not match any known layout: "
                    f"{locators['spinner_options_candidates']}"
                )

            self.logger.info(f"[{theme_name}][spinner] options resolved via {options_locator}")

            spinner_options = []
            for element in self.find_visible_elements(options_locator):
                spinner_options.append(element.text)

            self.press_back()
            self.sleep(0.5)

            option_results = []

            for option in spinner_options:
                self.click(locators["spinner"])
                self.sleep(1)

                target = None
                for element in self.find_visible_elements(options_locator):
                    if element.text == option:
                        target = element
                        break

                if target is None:
                    self.logger.error(
                        f"[{theme_name}][spinner] option '{option}' not reachable in the open popup"
                    )

                    self.press_back()
                    self.sleep(0.5)

                    option_results.append({
                        "option": option,
                        "value_after": None,
                        "applied": False,
                        "reachable": False
                    })
                    continue

                target.click()
                self.sleep(1)

                value = (self.get_text(locators["spinner_text"]) or "").strip()
                applied = value == option

                self.logger.info(
                    f"[{theme_name}][spinner] '{option}' -> '{value}' applied={applied}"
                )

                option_results.append({
                    "option": option,
                    "value_after": value,
                    "applied": applied,
                    "reachable": True
                })

            failed_options = [result["option"] for result in option_results if not result["applied"]]

            selected_option = spinner_options[-1] if spinner_options else None
            value_after = (self.get_text(locators["spinner_text"]) or "").strip()

            self.logger.info(
                f"[{theme_name}][spinner] {value_before} -> {value_after} "
                f"checked={len(option_results)}/{len(spinner_options)} failed={failed_options}"
            )

            theme_results["interactions"]["spinner"] = {
                "options": spinner_options,
                "option_count": len(spinner_options),
                "value_before": value_before,
                "option_results": option_results,
                "options_checked": len(option_results),
                "failed_options": failed_options,
                "all_options_selectable": bool(option_results) and not failed_options,
                "selected_option": selected_option,
                "value_after": value_after,
                "updated": bool(selected_option) and value_after == selected_option
            }

            displayed = self.is_element_visible(locators["save_button"])
            enabled = (self.get_attribute(locators["save_button"], "enabled") or "").lower() == "true"

            clicked = False
            if displayed and enabled:
                self.click(locators["save_button"])
                self.sleep(1)
                clicked = True

            self.logger.info(f"[{theme_name}][save_button] displayed={displayed} enabled={enabled} clicked={clicked}")

            theme_results["interactions"]["save_button"] = {
                "displayed": displayed,
                "enabled": enabled,
                "clicked": clicked,
                "screen_intact_after_click": self.is_element_visible(locators["edit_text"])
            }

            theme_results["all_controls_updated"] = all([
                theme_results["interactions"]["edit_text"]["updated"],
                theme_results["interactions"]["checkbox_1"]["updated"],
                theme_results["interactions"]["checkbox_2"]["updated"],
                theme_results["interactions"]["star"]["updated"],
                theme_results["interactions"]["radio_buttons"]["all_selectable"],
                theme_results["interactions"]["radio_buttons"]["single_selection_enforced"],
                theme_results["interactions"]["toggle_1"]["switched_on"],
                theme_results["interactions"]["toggle_1"]["switched_off"],
                theme_results["interactions"]["toggle_2"]["switched_on"],
                theme_results["interactions"]["toggle_2"]["switched_off"],
                theme_results["interactions"]["spinner"]["updated"],
                theme_results["interactions"]["spinner"]["all_options_selectable"]
            ])

            theme_results["error_dialog_displayed"] = self.is_element_visible(
                ViewsLocators.CONTROLS_ERROR_DIALOG_LOCATOR, timeout=2)

            self.press_back()
            self.sleep(1)

            theme_results["returned_to_menu"] = self.is_element_visible(locators["entry"])

            self.logger.info(
                f"[{theme_name}] controls_displayed={theme_results['all_controls_displayed']} "
                f"controls_updated={theme_results['all_controls_updated']} "
                f"returned_to_menu={theme_results['returned_to_menu']}"
            )

            results["themes"][theme_name] = theme_results

        session_menu_displayed = self.is_element_visible(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR)

        list_scrollable = self.is_element_visible(
            ViewsLocators.SCROLLABLE_CONTAINER_LOCATOR, timeout=2)

        if list_scrollable:
            self.scroll_to_end()
            self.scroll_to_beginning()
        else:
            self.logger.info("[session] menu fits on screen - skipping scroll checks")

        responsive = self.is_element_visible(ViewsLocators.LIGHT_THEME_LOCATOR)

        session_error_dialog = self.is_element_visible(
            ViewsLocators.CONTROLS_ERROR_DIALOG_LOCATOR, timeout=2)

        themes_passed = [
            theme for theme, theme_result in results["themes"].items()
            if theme_result["all_controls_displayed"] and theme_result["all_controls_updated"]
        ]

        themes_failed = [
            theme for theme in results["themes"] if theme not in themes_passed
        ]

        self.logger.info(
            f"[session] menu_displayed_after_theme={session_menu_displayed} "
            f"app_responsive={responsive} error_dialog={session_error_dialog} "
            f"themes_passed={len(themes_passed)}/{len(results['themes'])} failed={themes_failed}"
        )

        results["session"] = {
            "menu_displayed_after_theme": session_menu_displayed,
            "list_scrollable": list_scrollable,
            "app_responsive": responsive,
            "error_dialog_displayed": session_error_dialog,
            "no_crash_or_anr": responsive and not session_error_dialog,
            "themes_validated": len(results["themes"]),
            "themes_passed": themes_passed,
            "themes_failed": themes_failed
        }

        return results
    

    def navigate_to_date_widgets(self):
        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.DATE_WIDGETS_LOCATOR)
        self.click(ViewsLocators.INLINE_LOCATOR)

        screen_size = self.driver.get_window_size()

        center_y = int(screen_size["height"] * 0.37)
        start_x = int(screen_size["width"] * 0.31)
        end_x = int(screen_size["width"] * 0.69)

        self.swipe_by_coordinates(start_x, center_y, end_x, center_y)

        return True

    def navigate_to_drag_and_drop(self):
        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.DRAG_AND_DROP_LOCATOR)

        self.drag_and_drop(ViewsLocators.DRAG_DOT_1_LOCATOR, ViewsLocators.DRAG_DOT_2_LOCATOR)

        result_text = self.get_text(ViewsLocators.DRAG_RESULT_TEXT_LOCATOR)
        self.logger.info(f"Drag and drop result text: {result_text}")

        return result_text

    def navigate_to_expandable_lists(self):
        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.EXPANDABLE_LISTS_LOCATOR)
        self.click(ViewsLocators.CUSTOM_ADAPTER_LOCATOR)
        self.click(ViewsLocators.PEOPLE_NAMES_LOCATOR)

        self.long_press(ViewsLocators.ARNOLD_NAME_LOCATOR)

        is_sample_menu_visible = self.is_element_visible(ViewsLocators.SAMPLE_MENU_LOCATOR)

        if is_sample_menu_visible:
            self.logger.info("Sample menu is visible after long press on Arnold, clicking on Sample action")
            self.click(ViewsLocators.SAMPLE_ACTION_LOCATOR)
            return True

        self.logger.warning("Sample menu is NOT visible after long press on Arnold")
        return False





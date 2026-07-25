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

        menu_items = [element.text for element in self.find_visible_elements(ViewsLocators.VIEWS_LIST_ITEMS_LOCATOR)]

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
        
        # ---------------- 3D Transition ----------------
        self.logger.info("Navigating to Transition section")
        self.click(ViewsLocators.TRANSITION_LOCATOR)

        transition_results = []

        total_transition_options = len(self.find_visible_elements(ViewsLocators.TRANSITION_LOCATOR_OPTIONS))

        for i in range(total_transition_options):
            transition_options = self.find_visible_elements(ViewsLocators.TRANSITION_LOCATOR_OPTIONS)

            option_name = transition_options[i].text
            self.logger.info(f"Opening: {option_name}")

            transition_options[i].click()

            self.sleep(2)

            is_visible = self.is_element_visible(ViewsLocators.TRANSITION_PICTURES_LOCATOR)
            
            transition_results.append({
                "option": option_name,
                "status": "Passed" if is_visible else "Failed"
            })

            self.click(ViewsLocators.TRANSITION_PICTURES_LOCATOR)

        self.press_back()

        # ---------------- Interpolators ----------------
        self.logger.info("Navigating to Interpolators section")
        self.click(ViewsLocators.INTERPOLATORS_LOCATOR)

        interpolators_results = []

        self.click(ViewsLocators.INTERPOLATORS_SPINNER_LOCATOR)
        
        self.sleep(1)
        
        interpolators_options = self.find_visible_elements(ViewsLocators.INTERPOLATORS_LOCATOR_OPTIONS)
        total = len(interpolators_options)

        for i in range(total):
            
            interpolators_options = self.find_visible_elements(ViewsLocators.INTERPOLATORS_LOCATOR_OPTIONS)
            
            option_name = interpolators_options[i].text
            self.logger.info(f"Opening: {option_name}")

            interpolators_options[i].click()

            self.sleep(2)

            is_visible = self.is_element_visible(ViewsLocators.INTERPOLATORS_PICTURES_LOCATOR)
            
            interpolators_results.append({
                "option": option_name,
                "status": "Passed" if is_visible else "Failed"
            })

            if i < total - 1:  
                self.click(ViewsLocators.INTERPOLATORS_SPINNER_LOCATOR)
                self.sleep(1)

        self.press_back()

        # ---------------- Push ----------------
        self.logger.info("Navigating to Push section")
        self.click(ViewsLocators.PUSH_LOCATOR)

        push_results = []

        self.click(ViewsLocators.PUSH_SPINNER_LOCATOR)
        
        self.sleep(1)
        
        push_options = self.find_visible_elements(ViewsLocators.PUSH_LOCATOR_OPTIONS)
        total = len(push_options)

        for i in range(total):
            
            push_options = self.find_visible_elements(ViewsLocators.PUSH_LOCATOR_OPTIONS)
            
            option_name = push_options[i].text
            self.logger.info(f"Opening: {option_name}")

            push_options[i].click()

            self.sleep(2)

            is_visible = self.is_element_visible(ViewsLocators.PUSH_PICTURES_LOCATOR)
            
            push_results.append({
                "option": option_name,
                "status": "Passed" if is_visible else "Failed"
            })

            if i < total - 1:  
                self.click(ViewsLocators.PUSH_SPINNER_LOCATOR)
                self.sleep(1)

        self.press_back()

        # ---------------- Shake ----------------
        self.logger.info("Navigating to Shake section")
        self.click(ViewsLocators.SHAKE_LOCATOR)

        enter_password = "TestPassword"

        self.enter_text(ViewsLocators.SHAKE_TEXTBOX_LOCATOR, enter_password)
        self.click(ViewsLocators.SHAKE_LOGIN_LOCATOR)

        value = self.get_attribute(ViewsLocators.SHAKE_TEXTBOX_LOCATOR, "text")

        return transition_results, interpolators_results, push_results, value
    

    def validate_all_auto_complete_flows(self, top, bottom, scroll_c, contacts, contacts_hint, multi, invalid_text):
            self.logger.info("Running ALL Auto Complete flows in one session")

            self.click(ViewsLocators.VIEWS_LOCATOR)
            self.click(ViewsLocators.AUTO_COMPLETE_LOCATOR)     

            results = {"screen_top": {}, "screen_bottom": {},
                    "scroll": {"textbox1": {}, "textbox2": {}},
                    "contacts": {}, "contacts_hint": {}, "multiple": {}}

            # ---------------- 1. Screen Top ----------------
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

            self.hide_keyboard(); self.press_back(); self.sleep(1)

            # ---------------- 2. Screen Bottom --------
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

            self.hide_keyboard(); self.press_back(); self.sleep(1)

            # ---------------- 3. Scroll -----
            self.click(ViewsLocators.SCREEN_SCROLL_LOCATOR)
            self.scroll_to_end()

            for key, locator in (
                ("textbox1", ViewsLocators.SCREEN_SCROLL_COUNTRY_TEXTBOX1_LOCATOR),
                ("textbox2", ViewsLocators.SCREEN_SCROLL_COUNTRY_TEXTBOX2_LOCATOR),
            ):
                for c in scroll_c:
                    self.hide_keyboard(); self.sleep(0.5)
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
                self.hide_keyboard(); self.sleep(0.5)

                self.clear_text(locator)
                self.enter_text(locator, invalid_text)
                self.sleep(1)

                inv = (self.get_attribute(locator, "text") or "").strip()

                results["scroll"][key]["invalid_value"] = inv
                results["scroll"][key]["invalid_preserved"] = inv == invalid_text

            self.hide_keyboard(); self.press_back(); self.sleep(1)

            # ---------------- 4. Contacts ------------------
            self.click(ViewsLocators.CONTACTS_LOCATOR)
            for name in contacts:

                self.hide_keyboard(); self.sleep(0.5)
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
            self.hide_keyboard(); self.sleep(0.5)

            self.clear_text(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR)
            self.enter_text(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR, invalid_text)
            self.sleep(1)

            inv = (self.get_attribute(ViewsLocators.CONTACTS_NAME_TEXTBOX_LOCATOR, "text") or "").strip()

            results["contacts"]["invalid_value"] = inv
            results["contacts"]["invalid_preserved"] = inv == invalid_text

            self.hide_keyboard(); self.press_back(); self.sleep(1)

            # ---------------- 5. Contacts with Hint -----------
            self.click(ViewsLocators.CONTACTS_WITH_HINT_LOCATOR)

            for name in contacts_hint:
                expected = name.lstrip("*").strip()
                self.hide_keyboard(); self.sleep(0.5)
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
            self.hide_keyboard(); self.sleep(0.5)

            self.clear_text(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR)
            self.enter_text(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR, invalid_text)
            self.sleep(1)

            inv = (self.get_attribute(ViewsLocators.CONTACTS_NAME_WITH_HINT_TEXTBOX_LOCATOR, "text") or "").strip()

            results["contacts_hint"]["invalid_value"] = inv
            results["contacts_hint"]["invalid_preserved"] = inv == invalid_text
            self.hide_keyboard(); self.press_back(); self.sleep(1)

            # ---------------- 6. Multiple items ----------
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

    def navigate_to_date_widgets(self):

        self.click(ViewsLocators.VIEWS_LOCATOR)
        self.click(ViewsLocators.DATE_WIDGETS_LOCATOR)
        self.click(ViewsLocators.INLINE_LOCATOR)

        screen_size = self.driver.get_window_size()

        center_y = int(screen_size["height"] * 0.37)
        start_x = int(screen_size["width"] * 0.31)
        end_x = int(screen_size["width"] * 0.69)

        self.swipe_by_coordinates(
            start_x,
            center_y,
            end_x,
            center_y
        )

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

        else:
            self.logger.warning("Sample menu is NOT visible after long press on Arnold")

            return False
        
    
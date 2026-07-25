# Python Appium PyTest Automation Framework

A mobile test automation framework for Android, built with **Python**, **Appium**, **PyTest**, and a layered **Page Object Model**.

Exercised against the [ApiDemos](https://github.com/appium/android-apidemos) reference app — 23 tests covering app lifecycle, menu navigation, preferences, animations, autocomplete widgets, and gesture interactions.

```
23 passed in 461.89s (0:07:41)     Pixel 6 · Android · UiAutomator2
```

---

## What this demonstrates

* **Three-layer page architecture** — generic Selenium actions, Android-specific actions, and screen-level business workflows kept in separate tiers
* **Locators separated from behaviour** — every screen's selectors live in their own module, so a UI change touches one file
* **Explicit waits throughout** — no blanket implicit wait; each interaction states the condition it is waiting on
* **Gesture coverage beyond taps** — drag and drop, long press, radial swipe, scroll-to-end, keycode input
* **Session isolation** — a fresh Appium session per test, so no test inherits state from the one before it
* **Structured logging** — every action logs its locator, making a failed run readable without a rerun

---

## Tech Stack

| Technology | Purpose |
| --- | --- |
| Python 3.10+ | Language |
| Appium (UiAutomator2) | Mobile automation |
| PyTest | Test framework and fixtures |
| Selenium | WebDriver primitives |
| pytest-html | HTML reporting |
| JUnit XML | CI-consumable results |

---

## Project Structure

```text
Python-Appium-PyTest-Automation-Framework
│
├── config/
│   └── settings.py                    # Desired capabilities, paths, timeouts
│
├── Locators/
│   ├── HomePage_Locators.py
│   ├── Preference_Locators.py
│   └── Views_Locators.py
│
├── Pages/
│   ├── Core_BasePage.py               # Platform-agnostic actions
│   ├── Android_BasePage.py            # Android-specific actions
│   ├── HomePage.py
│   ├── PreferenceSection.py
│   └── ViewsSection.py
│
├── Tests/
│   ├── test_cases.py                  # Home page and app lifecycle
│   ├── test_preference_cases.py
│   └── test_views_cases.py
│
├── utils/
│   └── logger.py
│
├── Logs/
├── Reports/
│   ├── html/
│   └── junit/
├── Screenshots/
│
├── conftest.py                        # Driver fixture, session setup/teardown
├── pytest.ini
├── requirements.txt
└── README.md
```

---

## Architecture

### `CoreBasePage`

Platform-agnostic interaction layer. Every method logs the locator it acts on.

* Element finders — present, visible, clickable
* Explicit wait wrappers
* Click, text entry, clear, get text, get attribute
* Visibility and state assertions
* Scrolling via `UiScrollable`

### `AndroidBasePage`

Extends `CoreBasePage` with the Android surface area.

* App lifecycle — launch, restart, background, terminate, query state
* Package, activity, and version introspection
* Keycode input and hardware key actions
* Gestures — swipe, drag and drop, long press, tap by coordinates
* Element bounds resolution
* Keyboard handling
* Screenshot capture

### Page Objects

One class per screen. Each owns its workflows and returns structured results for the test layer to assert against, rather than asserting internally:

```python
return {
    "title": title,
    "page_loaded": page_loaded,
    "menu_items": menu_items,
    "menu_count": len(menu_items),
}
```

Keeping assertions in the test layer means one page object can serve several tests with different expectations.

---

## Prerequisites

* Python 3.10+
* Node.js (Appium is distributed via npm)
* Appium Server 2.x
* Android Studio + Android SDK
* Java JDK
* An Android emulator or connected device

Install Appium and the Android driver:

```bash
npm install -g appium
appium driver install uiautomator2
```

Verify:

```bash
python3 --version
appium --version
appium driver list --installed
adb devices
```

---

## Setup

### Clone

```bash
git clone https://github.com/Jatin-Bhardwaj16/Python-Appium-PyTest-Automation-Framework.git
cd Python-Appium-PyTest-Automation-Framework
```

### Virtual environment

```bash
python3 -m venv .venv
```

macOS / Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### Dependencies

```bash
pip install -r requirements.txt
```

### Test application

The suite runs against `ApiDemos-debug.apk`. Download it from the
[appium/android-apidemos releases](https://github.com/appium/android-apidemos/releases)
and place it in the project root.

> **Note:** `config/settings.py` currently points at an absolute path outside
> the repository. Update `app` to a path that resolves on your machine — a
> repo-relative path is recommended so the suite is portable:
>
> ```python
> import os
> APP_PATH = os.path.join(os.path.dirname(__file__), "..", "ApiDemos-debug.apk")
> ```

### Capabilities

Configured in `config/settings.py`:

```python
"capabilities": {
    "platformName": "Android",
    "automationName": "UiAutomator2",
    "deviceName": "Pixel 6",
    "app": APP_PATH,
    "appPackage": "io.appium.android.apis",
    "appActivity": ".ApiDemos",
}
```

---

## Running the suite

Start the Appium server:

```bash
appium
```

Confirm a device is attached:

```bash
adb devices
```

Then:

```bash
# Everything
pytest

# Verbose, with live logs
pytest -v

# One file
pytest Tests/test_views_cases.py

# One test
pytest Tests/test_views_cases.py::test_drag_and_drop

# Everything except the long autocomplete suite
pytest -k "not auto_complete"
```

A full run takes roughly 8 minutes. Each test opens and closes its own Appium
session, which accounts for about a minute of that total.

---

## Reporting

**HTML** — `Reports/html/report.html`

```bash
open Reports/html/report.html
```

**JUnit XML** — `Reports/junit/junit.xml`, for CI consumption.

**Logs** — written to `Logs/`, one line per action:

```text
2026-07-25 19:21:00 | INFO | main | AppiumSetup | START TEST: test_is_home_page_displayed
2026-07-25 19:21:00 | INFO | main | HomePage   | Verifying ApiDemos home page
2026-07-25 19:21:00 | INFO | main | HomePage   | Checking if element is visible: ('xpath', '//android.widget.TextView[@text="API Demos"]')
```

**Screenshots** — captured to `Screenshots/` on failure.

---

## Test Coverage

### App lifecycle and home page — `Tests/test_cases.py`

* Device information validation
* App installation verification
* App launch validation
* Home page rendering
* Package, activity, version, and app-state introspection
* App restart
* Backgrounding for a fixed duration
* Termination and post-termination state
* Page title retrieval
* Menu item enumeration
* Navigation through every home-screen menu item

### Preferences — `Tests/test_preference_cases.py`

* Preference dependency chain — enabling a checkbox to unlock a dependent field, then setting and confirming a value

### Views — `Tests/test_views_cases.py`

* Views list navigation, including scroll to end and back to top
* Animation section — 3D Transition, Interpolators, Push, and Shake, iterating every option in each spinner
* Auto Complete — all six variants (Screen Top, Screen Bottom, Scroll, Contacts, Contacts with Hint, Multiple Items), each with valid-prefix selection and a no-match negative case
* Date Widgets — radial drag on the inline time picker
* Drag and drop, asserting the resulting status text
* Expandable lists — long press to open a context menu and select an action

---

## Known Limitations

Documented rather than hidden — these are the parts I would fix before running
this against a device farm.

**Autocomplete selection uses coordinate taps.** The Auto Complete flows select
drop-down rows by tapping calculated screen positions rather than locating the
row element. Most sites derive the tap from the field's bounds, but the Screen
Bottom flow uses literal pixel values calibrated for 1080x2400, and several
others add a fixed pixel offset that does not scale with display density. These
will mis-tap on devices with a different resolution or density. The correct fix
is to query the `ListPopupWindow` directly — the same approach the Animation
tests already use for Spinner drop-downs.

**The time-picker drag is not asserted.** `navigate_to_date_widgets` performs
the swipe and returns `True` unconditionally, so the test cannot fail. It needs
to read the resulting hour back and assert on it.

**Animation coverage varies by screen size.** The option loops are bounded by
`len(find_visible_elements(...))`, so a device showing fewer rows silently
tests fewer options. The counts should be asserted rather than discovered.

**Fixed sleeps in the Views flows.** Several waits are `sleep(1)` or `sleep(2)`
rather than explicit conditions, which will flake on slower devices and loaded
CI emulators.

**No parallel execution.** Each test creates its own session sequentially.

---

## Roadmap

* Replace coordinate taps with locator-based drop-down selection
* Explicit waits in place of the remaining fixed sleeps
* Parallel execution via `pytest-xdist`
* GitHub Actions CI with an emulator matrix across densities
* Allure reporting
* Data-driven test parameterisation
* iOS support via XCUITest
* Device farm integration

---

## Design Notes

**Why keycodes instead of `send_keys` for autocomplete.** `send_keys` sets an
`AutoCompleteTextView`'s value without routing through the input connection, so
the filter never fires and no drop-down appears. Driving input through
`press_keycode` reproduces real typing and triggers the suggestion list.

**Why a session per test.** It costs roughly 2–3 seconds per test but
guarantees no test inherits app state from its predecessor. A module-scoped
driver would be faster and is a reasonable trade for read-only tests.

---

## Author

**Jatin Bhardwaj**
[github.com/Jatin-Bhardwaj16](https://github.com/Jatin-Bhardwaj16)

---

## License

Released under the MIT License. See [LICENSE](LICENSE).

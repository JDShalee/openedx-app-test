import time

import allure
import pytest
from appium.options.android.common import app
from selenium.webdriver import ActionChains
from selenium.webdriver.support.expected_conditions import element_to_be_selected

from framework import expect
from framework.element import Element
from tests.android.pages.android_main_dashboard import AndroidMainDashboard
from tests.android.pages.android_course_dashboard import AndroidCourseDashboard
from tests.common import values
from tests.common.enums import ScrollDirections
from tests.common.enums.attributes import ElementAttribute
from tests.conftest import SessionData


@allure.epic("ANDROID REGRESSION")
@allure.feature("Main Dashboard")
@allure.feature("user can navigate between tabs on main dashboard page")
@allure.suite("ANDROID REGRESSION")
@pytest.mark.ANDROID
@pytest.mark.ANDROID_REGRESSION
class TestAndroidMainDashboard:
    """
    Main Dashboard screen's Test Case
    """

    def test_validate_ui_elements(self, android_login, setup_logging):
        """
        Scenarios:
           Verify following contents are visible on screen,
               Screen Title, Discover Tab
               Profile Tab, Programs Tab, Profile tab
           Verify that Discover tab will be selected by default
           Verify that clicking each tab will load its screen
        """

        Element.set_driver(android_login)
        Element.set_logger(setup_logging)
        main_dashboard_page = AndroidMainDashboard()
        course_dashboard_page = AndroidCourseDashboard()

        with allure.step("Verify the screen title matches the selected tab by changing to each tab"):
            tabs_config = [
                {
                    "name": "Learn",
                    "element": main_dashboard_page.learn_tab,
                    "tab_desc": values.MAIN_DASHBOARD_LEARN_TAB,
                    "title_element": main_dashboard_page.learn_title,
                    "title_desc": values.MAIN_DASHBOARD_LEARN_TAB
                },
                {
                    "name": "Discover",
                    "element": main_dashboard_page.discover_tab,
                    "tab_desc": values.DISCOVER_SCREEN_HEADING,
                    "title_element": main_dashboard_page.discover_title,
                    "title_desc": values.DISCOVERY_SCREEN_TITLE
                },
                {
                    "name": "Profile",
                    "element": main_dashboard_page.profile_tab,
                    "tab_desc": values.MAIN_DASHBOARD_PROFILE_TAB,
                    "title_element": main_dashboard_page.profile_title,
                    "title_desc": values.MAIN_DASHBOARD_PROFILE_TAB
                }
            ]

        for index, current_tab in enumerate(tabs_config):
            with allure.step(f"Navigate to and verify tab: {current_tab['name']}"):

                # Verify this tab is NOT selected before clicking (skipping the first tab 'Learn' since it's open by default)
                if index > 0:
                    expect(current_tab["element"]).not_.to_be_selected()

                # Perform the click navigation (safely without wrapping in an assert)
                current_tab["element"].click()

                # Assertions for active state and title match
                expect(current_tab["element"]).to_be_selected()
                expect(current_tab["element"]).to_have(current_tab["tab_desc"], ElementAttribute.CONTENT_DESC)
                expect(current_tab["title_element"]).to_have(current_tab["title_desc"], ElementAttribute.TEXT)

        with allure.step("Return to Learn tab"):
            tabs_config[0]["element"].click()
            expect(tabs_config[0]["title_element"], "Learn").to_have(values.MAIN_DASHBOARD_LEARN_TAB)

        with allure.step("Change the orientation to Landscape and then to Portrait"):
            SessionData.driver.orientation = "Landscape"
            expect(main_dashboard_page.learn_title, "Learn").to_have(values.MAIN_DASHBOARD_LEARN_TAB)
            expect(main_dashboard_page.learn_tab).to_be_selected()
            SessionData.driver.orientation = "Portrait"

        with allure.step("Verify the icons of each tab"):
            expect(main_dashboard_page.learn_icon).to_exist()
            expect(main_dashboard_page.discover_icon).to_exist()
            expect(main_dashboard_page.profile_icon).to_exist()

        with allure.step("Verify the spelling of each tab"):
            expect(main_dashboard_page.learn_text, "Learn").to_have(values.MAIN_DASHBOARD_LEARN_TAB)
            expect(main_dashboard_page.discover_text, "Discover").to_have(values.MAIN_DASHBOARD_DISCOVER_TAB)
            expect(main_dashboard_page.profile_text, "Profile").to_have(values.MAIN_DASHBOARD_PROFILE_TAB)

        with allure.step("Verify the app behavior after moving the app to the background and then re-opening the app"):
            SessionData.driver.background_app(5)
            expect(main_dashboard_page.learn_tab).to_exist()

        with allure.step("Verify that double-clicking on any selected tab does nothing"):
            double_click_element = main_dashboard_page.learn_tab
            SessionData.driver.execute_script(
                "mobile: doubleClickGesture",
                {"elementId": double_click_element.element}
            )
            expect(main_dashboard_page.learn_tab).to_exist()

        with allure.step("Verify that tapping on the selected tab title does nothing"):
            main_dashboard_page.learn_title.click()
            expect(main_dashboard_page.learn_title).to_exist()

        with allure.step("Verify the primary course is loaded successfully"):
            main_dashboard_page.primary_course.click()
            main_dashboard_page.android_loading_circle.wait_to_disappear(30,False)
            if course_dashboard_page.allow_notifications_button.exists(raise_exception=False):
                course_dashboard_page.allow_notifications_button.click()
            course_dashboard_page.back_button.click()

        with allure.step("Verify the app behavior when we reload it after killing"):
            SessionData.driver.terminate_app("org.edx.mobile")
            time.sleep(3)
            SessionData.driver.activate_app("org.edx.mobile")
            expect(main_dashboard_page.learn_tab).to_exist()

    def test_validate_programs_switcher(self, android_login, setup_logging):
        """
        Scenarios:
           Verify following contents are visible on screen,
               Courses switcher
               Profile Tab, Programs Tab, Profile tab
           Verify that clicking courses switcher will open dropdown
           Verify that dropdown has courses and programs options in it
           Verify that clicking each menu will load its screen
        """

        Element.set_driver(android_login)
        Element.set_logger(setup_logging)
        main_dashboard_page = AndroidMainDashboard()

        with allure.step("Validation of programs switcher"):
            assert main_dashboard_page.switcher_label_courses.exists()
            main_dashboard_page.switcher_label_courses.click()
            assert main_dashboard_page.find_by_text_on_screen("Courses")
            assert main_dashboard_page.find_by_text_on_screen("Programs")
            main_dashboard_page.find_by_text_on_screen("Courses").click()
            assert main_dashboard_page.switcher_label_courses.exists()
            main_dashboard_page.switcher_label_courses.click()
            main_dashboard_page.find_by_text_on_screen("Programs").click()
            assert main_dashboard_page.switcher_label_programs.exists()
            main_dashboard_page.switcher_label_programs.click()
            main_dashboard_page.find_by_text_on_screen("Courses").click()

    def test_validate_view_all_courses(self, android_login, setup_logging):
        """
        Scenarios:
           Verify following contents are visible on screen,
               Courses switcher
               Profile Tab, Programs Tab, Profile tab
           Verify that clicking courses switcher will open dropdown
           Verify that dropdown has courses and programs options in it
           Verify that clicking each menu will load its screen
        """

        Element.set_driver(android_login)
        Element.set_logger(setup_logging)
        main_dashboard_page = AndroidMainDashboard()
        course_dashboard_page = AndroidCourseDashboard()

        with allure.step("Validation of view all courses"):
            main_dashboard_page.view_all_course_link.click()
            time.sleep(5)
            assert course_dashboard_page.all_courses_label.exists()
            assert course_dashboard_page.all_label.exists()
            assert course_dashboard_page.all_label.click()
            assert course_dashboard_page.in_progress.exists()
            assert course_dashboard_page.in_progress.click()
            assert course_dashboard_page.completed_course.exists()
            assert course_dashboard_page.completed_course.click()
            expect(course_dashboard_page.empty_state_title).to_have("No Completed Courses")
            assert course_dashboard_page.expired_courses.exists()
            assert course_dashboard_page.expired_courses.click()
            expect(course_dashboard_page.empty_state_title).to_have("No Expired Courses")
            course_dashboard_page.back_navigation_button.click()
            expect(main_dashboard_page.learn_tab).to_exist()

        with allure.step("Validation of view all course through courses"):
            main_dashboard_page.course_carousel.swipe_horizontal_on_element(direction=ScrollDirections.LEFT, swipe_percent=0.8)
            main_dashboard_page.view_all_filter_card.click()
            course_dashboard_page.back_navigation_button.click()

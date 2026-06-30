"""Android - Regression - Registration with Email and Password"""

import time

import allure
import pytest

from framework import Element, expect
from tests.android.pages.android_landing import AndroidLanding
from tests.android.pages.android_main_dashboard import AndroidMainDashboard
from tests.android.pages.android_profile import AndroidProfile
from tests.android.pages.android_sign_in import AndroidSignIn
from tests.android.pages.android_whats_new import AndroidWhatsNew
from tests.common import values, utils
from tests.common.enums import ScrollDirections
from tests.common.globals import Globals
from tests.conftest import SessionData


@allure.epic("Accounts")
@allure.feature("Sign In")
@allure.story("user can only sign in with valid email and password")
@allure.suite("ANDROID REGRESSION")
@pytest.mark.ANDROID
@pytest.mark.ANDROID_ACCOUNTS
@pytest.mark.ANDROID_REGRESSION
class TestAccountSignInWithEmailAndPassword:
    """Test Account Sign In with Email and Password"""

    def test_signin_validate_ui_elements(self, set_capabilities, setup_logging):

        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        android_sign_in = AndroidSignIn()

        with allure.step("verify “Sign in“ button exists on landing page"):
            expect(android_landing.screen_title).to_have(values.LANDING_MESSAGE)
            assert android_landing.signin_button.exists()

        with allure.step("Click on Sign in button"):
            assert android_landing.load_signin_screen()
            expect(android_sign_in.signin_title, "Sign in screen not loaded successfully").to_have(values.SIGN_IN_TEXT)
            expect(android_sign_in.sign_in_description).to_have(values.SIGN_IN_MESSAGE)
            expect(android_sign_in.honor_code).to_exist()

        with allure.step("Change the orientation and verify the scroll"):
            SessionData.driver.orientation = "Landscape"
            android_sign_in.signin_button.scroll_into_view_via_uiautomator()
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)
            SessionData.driver.orientation = "Portrait"

        with allure.step("verify social login buttons are enabled"):
            expect(android_sign_in.continue_with_social_signin).to_exist()
            social_buttons = [
                android_sign_in.google_auth_button,
                android_sign_in.get_facebook_auth_button,
                android_sign_in.get_microsoft_auth_button
            ]
            for auth_btn in social_buttons:
                expect(auth_btn).to_be_enabled()

        with allure.step("verify the Email, password field headings texts and Sign In button"):
            expect(android_sign_in.or_sign_in_with_email).to_exist()
            sign_in_form_matrix = [
                (android_sign_in.sign_in_email_label, values.EMAIL_OR_USERNAME, android_sign_in.sign_in_tf_email),
                (android_sign_in.sign_in_password_label, values.PASSWORD, android_sign_in.sign_in_password_field)
            ]

            for label_el, expected_val, input_el in sign_in_form_matrix:
                expect(label_el).to_have(expected_val)
                expect(input_el).to_be_clickable()
            expect(android_sign_in.signin_button).to_exist()

        with allure.step("Verify back icon is working properly and click on signin"):
            expect(android_sign_in.back_button).to_exist()
            android_sign_in.back_button.click()
            assert android_landing.load_signin_screen()

        with allure.step("Kill the app and verify the behavior"):
            SessionData.driver.terminate_app("org.edx.mobile")
            time.sleep(3)
            SessionData.driver.activate_app("org.edx.mobile")
            assert android_landing.load_signin_screen()

        with allure.step("verify the placeholder text in email and password edit field"):
            expect(android_sign_in.email_placeholder_txt, "Enter email or username").to_have(values.EMAIL_PLACEHOLDER_TEXT)
            expect(android_sign_in.password_placeholder_txt, "Enter password").to_have(values.PASSWORD_PLACEHOLDER_TEXT)


    @pytest.mark.parametrize(
        "invalid_user_id, unregistered_user_id",
        [
            ("john doe", "johndoe"),
            ("abc@gmail", "abc001188@gmail.com")
        ]
    )
    def test_account_incorrect_signin(self, set_capabilities, setup_logging,invalid_user_id,
                                      unregistered_user_id):

        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        android_sign_in = AndroidSignIn()
        global_contents = Globals(setup_logging)

        signin_test_matrix = [
            (
                "Both fields blank",
                "", "",
                "Please enter your username or e-mail address and try again.", "email_field"
            ),
            (
                "Clear out the email/username field (Empty Email)",
                "", "12345678",
                "Please enter your username or e-mail address and try again.", "email_field"
            ),
            (
                "Valid username with empty password field (Empty Password)",
                global_contents.login_user_name, "",
                "Please enter your password and try again.", "password_field"
            ),
            (
                "Invalid Username/email with valid password (Wrong Username)",
                invalid_user_id, global_contents.login_password,
                "Invalid email or username", "toast"
            ),
            (
                "Invalid password configuration attempt (Wrong Password)",
                global_contents.login_user_name, "12900000",
                "Invalid credentials", "toast"
            ),
            (
                "Wrong Username and Wrong Password combined",
                invalid_user_id, "completely_wrong_pass_999",
                "Invalid email or username", "toast"
            ),
            (
                "Valid, unregistered username/email with correct password",
                unregistered_user_id, global_contents.login_password,
                "Invalid credentials", "toast"
            )
        ]

        # Process Matrix Execution
        for scenario, email, password, expected_msg, validation_type in signin_test_matrix:
            with allure.step(f"Step: {scenario}"):

                # Handle dynamic Email input states
                if email == "":
                    android_sign_in.sign_in_tf_email.clear()
                elif email != "NO_ACTION":
                    android_sign_in.sign_in_tf_email.clear()
                    android_sign_in.sign_in_tf_email.send_keys(email)

                # Handle dynamic Password input states
                if password == "":
                    android_sign_in.sign_in_password_field.clear()
                elif password != "NO_ACTION":
                    android_sign_in.sign_in_password_field.clear()
                    android_sign_in.sign_in_password_field.send_keys(password)

                # Submit Actions
                android_sign_in.signin_button.click()
                time.sleep(2)  # Wait for UI layout update processing

                # Conditional Assertions Engine
                if validation_type == "toast":
                    expect(android_sign_in.find_by_text_on_screen(expected_msg)).to_exist()
                elif validation_type == "email_field":
                    expect(android_sign_in.email_field_error).to_have(expected_msg)
                    # Fallback addition for the "Both Blank" condition layout check
                    if scenario == "Both fields blank":
                        expect(android_sign_in.password_field_error).to_have("Please enter your password and try again.")
                elif validation_type == "password_field":
                    expect(android_sign_in.password_field_error).to_have(expected_msg)

        # 5. Post-Execution Interface Checks
        with allure.step("verify eye icon on password field is enabled"):
            expect(android_sign_in.show_password_eye_icon).to_be_enabled()


    def test_account_signin_with_email_and_password(self,set_capabilities, setup_logging):
        """
        Verify sign in flow with email and password
        """
        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        main_dashboard_page = AndroidMainDashboard()
        profile_page = AndroidProfile()
        android_sign_in = AndroidSignIn()
        whats_new_page = AndroidWhatsNew()
        global_contents = Globals(setup_logging)



        with allure.step("Enter a valid email or username"):
            assert android_sign_in.sign_in_tf_email.send_keys(global_contents.login_user_name)

        with allure.step("Enter a valid password"):
            assert android_sign_in.sign_in_password_field.send_keys(global_contents.login_password)

        with allure.step("Click on Sign in button"):
            assert android_sign_in.signin_button.click()
            setup_logging.info(f"{global_contents.login_user_name} is successfully logged in")
            if whats_new_page.get_close_button.exists(raise_exception=False):
                assert whats_new_page.get_close_button.click()

        with allure.step("Goto Profile Tab"):
            assert main_dashboard_page.profile_tab.click()

        with allure.step("verify username and Full name"):
            expect(profile_page.profile_username).to_have(f"@{global_contents.login_user_name}")
            expect(profile_page.profile_txt_name).to_have(values.PROFILE_NAME_TEXT)

        with allure.step("Click on Settings icon"):
            assert profile_page.settings_button.click()
            profile_page.get_profile_txt_terms_of_use.scroll_vertically_from_element()

        with allure.step("Click on Log out button"):
            assert profile_page.profile_txt_logout.click()
            expect(profile_page.logout_prompt_logout_button_text).to_have(values.PROFILE_LOGOUT_BUTTON)

        with allure.step("Click on Log out button on the confirmation prompt"):
            assert profile_page.logout_prompt_logout_button_text.click()
            assert android_landing.signin_button.exists()

        with allure.step("Login with different credentials and logout"):
            assert android_landing.load_signin_screen()
            assert android_sign_in.sign_in_tf_email.send_keys(global_contents.rtester_user_name)
            assert android_sign_in.sign_in_password_field.send_keys(global_contents.rtester_user_password)
            assert android_sign_in.signin_button.click()
            assert main_dashboard_page.profile_tab.click()
            expect(profile_page.profile_username).to_have(f"@{global_contents.rtester_user_name}")
            expect(profile_page.profile_txt_name).to_have(values.RTESTER_NAME_TEXT)
            assert profile_page.settings_button.click()
            profile_page.get_profile_txt_terms_of_use.scroll_vertically_from_element()
            assert profile_page.profile_txt_logout.click()
            assert profile_page.logout_prompt_logout_button_text.click()
            assert android_landing.signin_button.exists()

        with allure.step("Verify user can login in Landscape"):
            assert android_landing.load_signin_screen()
            SessionData.driver.orientation = "Landscape"
            assert android_sign_in.sign_in_tf_email.send_keys(global_contents.rtester_user_name)
            assert android_sign_in.sign_in_password_field.scroll_into_view_via_uiautomator().send_keys(global_contents.rtester_user_password)
            assert android_sign_in.signin_button.click()
            time.sleep(3)
            SessionData.driver.orientation = "Portrait"
            assert main_dashboard_page.profile_tab.click()
            assert profile_page.settings_button.click()
            profile_page.get_profile_txt_terms_of_use.scroll_vertically_from_element()
            assert profile_page.profile_txt_logout.click()
            assert profile_page.logout_prompt_logout_button_text.click()
            assert android_landing.signin_button.exists()

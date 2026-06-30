"""
New Landing Test Module
"""

import allure
import pytest

from framework import expect, Element
from tests.android.pages.android_landing import AndroidLanding
from tests.android.pages.android_sign_in import AndroidSignIn
from tests.common import utils, values


@allure.epic("Accounts")
@allure.feature("Account Recovery")
@allure.story("user can recover forgotten password")
@allure.suite("ANDROID REGRESSION")
@pytest.mark.ANDROID
@pytest.mark.ANDROID_ACCOUNTS
@pytest.mark.ANDROID_REGRESSION
class TestAndroidForgotPassword:
    """
    Sign in screen's Test Case
    """

    def test_forgot_password_alert(self, set_capabilities, setup_logging):
        """
        Scenarios:
            Verify tapping 'Forgot password?' will  load 'Reset Password' screen
            Verify following contents are visible on 'Reset Password' alert,
            Alert Title, Alert Message, Email edit field, 'Reset Password' button
            Verify that check your email screen is shown after entering email
            Verify signin button is shown in check email screen
            Verify signin button will load 'Sign In' screen
        """
        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        android_sign_in = AndroidSignIn()

        with allure.step("Navigate to Forgot Password screen and verify layout"):
            android_landing.signin_button.click()
            expect(android_sign_in.signin_title, "Sign in screen not loaded successfully").to_have(values.SIGN_IN_TEXT)
            expect(android_sign_in.sign_in_description).to_have(values.SIGN_IN_MESSAGE)
            expect(android_sign_in.forgot_password_button).to_have(values.FORGOT_PASSWORD)

            android_sign_in.forgot_password_button.click()
            expect(android_sign_in.screen_title).to_have(values.FORGOT_PASSWORD_TITLE)
            expect(android_sign_in.forgot_password_title, "Forgot password").to_have(values.FORGOT_PASSWORD_TITLE)
            expect(android_sign_in.forgot_password_description).to_have(values.FORGOT_DESCRIPTION_TEXT)
            expect(android_sign_in.forgot_password_email_label).to_have(values.FORGOT_EMAIL_TITLE)
            expect(android_sign_in.forgot_password_email_placeholder).to_have("username@domain.com")
            expect(android_sign_in.sign_in_tf_email).to_exist()
            expect(android_sign_in.forgot_password_reset_button).to_exist()
            expect(android_sign_in.forgot_password_reset_button_label).to_have(values.RESET_PASSWORD_BUTTON)

        with allure.step("Verify the Back button closes the Forgot Password layout screen"):
            android_sign_in.back_button.click()
            expect(android_sign_in.signin_title, "Sign in").to_have(values.SIGN_IN_TEXT)

        with allure.step("Verify the error message with blank email field"):
            android_sign_in.forgot_password_button.click()
            android_sign_in.forgot_password_reset_button.click()
            expect(android_sign_in.email_field_error, "Please enter your e-mail address and try again.").to_have(values.FORGOT_PASSWORD_EMAIL_ERROR)

        with allure.step("Verify the error message with invalid email format structure"):
            random_invalid_email = utils.generate_random_credentials(6) + "@gmail"
            android_sign_in.sign_in_tf_email.send_keys(random_invalid_email)
            android_sign_in.forgot_password_reset_button.click()
            expect(android_sign_in.invalid_error_in_forgot_password_screen, "Invalid email").to_have(values.INVALID_EMAIL_IN_FORGOT_PASSWORD_SCREEN)
            android_sign_in.sign_in_tf_email.clear()

        with allure.step("Enter valid recovery email and request reset link"):
            random_email = utils.generate_random_credentials(8) + "@yopmail.com"
            android_sign_in.sign_in_tf_email.send_keys(random_email)
            android_sign_in.forgot_password_reset_button.click()

        with allure.step("Verify password recovery confirmation screen contents"):
            expect(android_sign_in.find_by_text_on_screen(
                f"We have sent a password recover instructions to your email {random_email}"
            )).to_exist()
            expect(android_sign_in.find_by_text_on_screen(values.FORGOT_RECOVER_TITLE_TEXT)).to_exist()
            expect(android_sign_in.password_recovery_sign_in_btn).to_have(values.SIGN_IN_TEXT)

        with allure.step("Return to Sign-In landing page view"):
            android_sign_in.password_recovery_sign_in_btn.click()
            expect(android_sign_in.sign_in_description).to_have(values.SIGN_IN_MESSAGE)

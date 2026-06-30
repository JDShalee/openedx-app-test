"""
Register Test Module
"""

import time
from sys import excepthook

import allure
import pytest
from appium.webdriver.common.appiumby import AppiumBy
from attr.setters import validate

from framework import Element, expect
from tests.android.pages.android_landing import AndroidLanding
from tests.android.pages.android_profile import AndroidProfile
from tests.android.pages.android_register import AndroidRegister
from tests.android.pages.android_main_dashboard import AndroidMainDashboard
from tests.android.pages.android_settings_page import AndroidSettingsPage
from tests.common import values
from tests.common.enums import ElementAttribute, ScrollDirections, GenderOptions
from tests.common.enums.general_enums import CountryAbbreviation, EducationLevel
from tests.common.exceptions import NotFoundError
from tests.common.globals import Globals
from tests.conftest import set_capabilities, SessionData



@allure.epic("Accounts")
@allure.feature("Registration")
@allure.story("user can register only with valid email and password")
@allure.suite("ANDROID REGRESSION")
@pytest.mark.ANDROID
@pytest.mark.ANDROID_ACCOUNTS
@pytest.mark.ANDROID_REGRESSION
class TestAndroidRegister:
    """
    Register screen's Test Case
    """

    def test_validate_ui_elements(self, set_capabilities, setup_logging):

        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        android_register = AndroidRegister()
        main_dashboard = AndroidMainDashboard()
        profile_page = AndroidProfile()
        settings_page = AndroidSettingsPage()
        global_contents = Globals(setup_logging)

        with allure.step("verify 'Register' button exists on landing page"):
            assert android_landing.register_button.exists()
            expect(android_landing.register_button_text).to_have(values.REGISTER)

        with allure.step("Click on Register button"):
            android_landing.register_button.click()
            expect(android_register.screen_title).to_have(values.REGISTER)

        with allure.step("Verify back icon is working properly"):
            android_register.back_button.click()
            android_landing.register_button.click()
            time.sleep(5)

        with allure.step("Rotate the device to Landscape"):
            SessionData.driver.orientation = "Landscape"
            time.sleep(3)
            Element.swipe_vertical_full_page(ScrollDirections.UP)
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)
            expect(android_register.register_title).to_have(values.REGISTER)
            SessionData.driver.orientation = "Portrait"
            Element.swipe_vertical_full_page(ScrollDirections.UP)
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)

        with allure.step("Verify the elements in the register screen"):
            expect(android_register.back_button).to_exist()
            expect(android_register.screen_title).to_have(values.REGISTER)
            expect(android_register.register_description).to_have(values.REGISTER_CREATE_ACCOUNT_MESSAGE)
            expect(android_register.continue_with_options).to_exist()
            for auth_field, auth_value in [
                (android_register.get_txt_google_auth, values.GOOGLE_AUTH_TEXT),
                (android_register.get_txt_facebook_auth, values.FACEBOOK_AUTH_TEXT),
                (android_register.get_txt_microsoft_auth, values.MICROSOFT_AUTH_TEXT)
            ]:
                expect(auth_field).to_have(auth_value, ElementAttribute.CONTENT_DESC)

            all_fields_matrix = [
                ("Name", android_register.name_field_label, values.REGISTER_FULL_NAME_TITLE, android_register.name_text_field, android_register.name_field_description, values.REGISTER_FULL_NAME_MESSAGE),
                ("Username", android_register.username_field_label, values.REGISTER_PUBLIC_USERNAME_TITLE, android_register.username_text_field, android_register.username_field_description, values.REGISTER_PUBLIC_USERNAME_MESSAGE),
                ("Email", android_register.email_field_label, values.REGISTER_EMAIL_TITLE, android_register.email_text_field, android_register.email_field_description, values.REGISTER_EMAIL_MESSAGE),
                ("Password", android_register.password_field_label, values.REGISTER_PASSWORD_TITLE, android_register.password_text_field, android_register.password_field_description, values.REGISTER_PASSWORD_MESSAGE),
                ("Country", android_register.country_field_label, values.REGISTER_COUNTRY_TITLE, android_register.country_text_field, android_register.country_field_description, values.REGISTER_COUNTRY_MESSAGE)
            ]
            for field_id, label_el, label_val, input_el, desc_el, desc_val in all_fields_matrix:
                expect(label_el).to_have(label_val)
                expect(input_el).to_be_clickable()
                expect(desc_el).to_have(desc_val)

                if field_id == "Email":
                    with allure.step("Scroll screen up to reveal remaining fields below the fold"):
                        Element.swipe_vertical_full_page(ScrollDirections.UP)
                        time.sleep(1) # Brief pause for screen stabilization

            expect(android_register.show_optional_field).to_exist()
            expect(android_register.honor_policy_text).to_have(values.REGISTER_HONOR_POLICY_TEXT)


        with allure.step("Verify show optional fields turn into hide optional fields"):
            assert android_register.show_optional_field.click()
            expect(android_register.hide_optional_field,"Hide optional fields").to_have(values.HIDE_OPTIONAL_FIELDS)

        with allure.step("Verify the highest level of educational options"):
            all_options = [
                EducationLevel.DOCTORATE.value,
                EducationLevel.MASTER_OR_PROFESSIONAL_DEGREE.value,
                EducationLevel.BACHELOR.value,
                EducationLevel.ASSOCIATE.value,
                EducationLevel.SECONDARY.value,
                EducationLevel.JUNIOR_TO_MIDDLE.value,
                EducationLevel.NO_FORMAL_EDUCATION.value,
                EducationLevel.OTHER.value
            ]
            android_register.education_level_dropdown.click()
            expect(android_register.search_field).to_exist()
            for option in all_options:
                option_locator = (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{option}")')
                target_element = Element(option_locator[0], option_locator[1])

                target_element.find(timeout=1, raise_exception=False)
                if not target_element.is_displayed():
                    android_register.sb_search_field.click()
                    android_register.sb_search_field.clear()
                    android_register.sb_search_field.send_keys(option)
                    time.sleep(1)  # Brief wait for list filtering

                expect(target_element).to_exist()
            android_register.close_sheet.click()

        with allure.step("Verify the gender options"):
            android_register.gender_field_dropdown.click()
            expect(android_register.gender_male_option, "Male").to_have(GenderOptions.MALE.value)
            expect(android_register.gender_female_option, "Female").to_have(GenderOptions.FEMALE.value)
            expect(android_register.gender_other_option, "Other").to_have(GenderOptions.OTHER.value)
            android_register.close_sheet.click()
            android_register.show_optional_field.click()

        with allure.step("Verify the dropdown in Country or Region of residence"):
            Element.swipe_vertical_full_page(ScrollDirections.UP)
            android_register.country_text_field.click()
            expect(android_register.get_register_country_selection_dialogue, "Country or Region of Residence").to_have(values.REGISTER_COUNTRY_PICKER_TITLE)
            android_register.close_sheet.click()
            android_register.back_button.click()


    def test_account_registration_unsuccessful_with_empty_fields(self,set_capabilities,setup_logging):

        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)

        android_landing = AndroidLanding()
        android_register = AndroidRegister()
        global_data = Globals(setup_logging)


        name = global_data.generate_random_credentials(6)
        username = global_data.generate_random_credentials(6)
        email = f"{global_data.generate_random_credentials(6)}@yopmail.com"
        password = global_data.generate_random_credentials(8) + "123"


        with allure.step("Open registration screen"):
            android_landing.register_button.click()
            time.sleep(5)

        with allure.step("Fill all fields except country and validate country error"):
            android_register.fill_fields_except(
                exclude_field="country",
                name=name,
                username=username,
                email=email,
                password=password
            )
            android_register.submit()
            time.sleep(3)
            Element.swipe_vertical_full_page(ScrollDirections.UP)
            expect(android_register.validate_error("country")).to_have(values.REGISTER_ERROR_SELECT_COUNTRY)

        with allure.step("Select country and prepare baseline field reset"):
            android_register.select_country()
            time.sleep(2)
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)

        validation_matrix = [
            ("name", values.REGISTER_ERROR_FULL_NAME),
            ("username", values.REGISTER_ERROR_USER_NAME),
            ("password", values.REGISTER_ERROR_PASSWORD),
            ("email", values.REGISTER_ERROR_EMAIL),
        ]

        for field_to_clear, expected_error in validation_matrix:
            with allure.step(f"Validate '{field_to_clear}' error when left empty"):

                # Exclude target and update balance structures
                android_register.fill_fields_except(
                    exclude_field=field_to_clear,
                    name=name,
                    username=username,
                    password=password,
                    email=email
                )

                android_register.submit()
                time.sleep(4)
                expect(android_register.validate_error(field_to_clear)).to_have(expected_error)


    def test_account_registration_fields_error(self,set_capabilities, setup_logging):
        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        register_page = AndroidRegister()
        main_dashboard = AndroidMainDashboard()
        profile_page = AndroidProfile()
        settings_page = AndroidSettingsPage()
        global_contents = Globals(setup_logging)

        with allure.step("Leave all fields empty and click on Create account button"):
            android_landing.register_button.click()
            time.sleep(3)
            assert register_page.btn_create_account.scroll_into_view_via_uiautomator().click()

        with allure.step("verify empty field validations"):
            expect(register_page.name_field_description).to_have(values.REGISTER_ERROR_FULL_NAME)
            expect(register_page.username_field_description).to_have(values.REGISTER_ERROR_USER_NAME)
            expect(register_page.email_field_description).to_have(values.REGISTER_ERROR_EMAIL)
            Element.swipe_vertical_full_page()
            expect(register_page.password_field_description).to_have(values.REGISTER_ERROR_PASSWORD)
            expect(register_page.country_field_description).to_have(values.REGISTER_ERROR_SELECT_COUNTRY)

        with allure.step("Enter Full Name and verify error message changes"):
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)
            full_name = global_contents.generate_random_credentials(6)
            register_page.name_text_field.send_keys(full_name)
            time.sleep(5)
            expect(register_page.name_field_description).to_have(values.REGISTER_FULL_NAME_MESSAGE)

        with allure.step("Verify username with blank space not valid"):
            register_page.username_text_field.send_keys("john doe")
            register_page.btn_create_account.scroll_into_view_via_uiautomator().click()
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)
            expect(register_page.username_field_description).to_have(values.REGISTER_ERROR_USER_NAME_BLANK_SPACE)

        with allure.step("Enter a valid username"):
            register_page.username_text_field.clear()
            username = global_contents.generate_random_credentials(6)
            register_page.username_text_field.send_keys(username)
            expect(register_page.username_field_description).to_have(values.REGISTER_PUBLIC_USERNAME_MESSAGE)

        with allure.step("Verify email validation"):
            register_page.email_text_field.send_keys("abc@gmail")
            register_page.btn_create_account.scroll_into_view_via_uiautomator().click()
            Element.swipe_vertical_full_page(ScrollDirections.DOWN)
            expect(register_page.email_field_description).to_have(values.REGISTER_ERROR_EMAIL_INVALID)

        with allure.step("Enter an already registered email “abc@gmail.com”"):
            register_page.email_text_field.clear()
            register_page.email_text_field.send_keys("abc@gmail.com")
            register_page.btn_create_account.scroll_into_view_via_uiautomator().click()
            time.sleep(3)
            expect(register_page.email_field_description).to_have(
                "This email is already associated with an existing account"
            )

        with allure.step("Enter a valid unregistered email"):
            register_page.email_text_field.clear()
            email = f"{global_contents.generate_random_credentials(6)}@yopmail.com"
            register_page.email_text_field.send_keys(email)
            expect(register_page.email_field_description).to_have(values.REGISTER_EMAIL_MESSAGE)

        with allure.step("Verify password validation"):
            test_passwords = ["abpzjedfgio", "12007691", "1a2b3c", "abc12345"]
            expected_errors = [
                "This password must contain at least 1 number.",
                "This password must contain at least 1 letter.",
                "This password is too short. It must contain at least 8 characters.",
                "This password is too common.",
            ]

            for password, error in zip(test_passwords, expected_errors):
                Element.swipe_vertical_full_page()
                register_page.password_text_field.clear()
                register_page.password_text_field.send_keys(password)
                Element.swipe_vertical_full_page(ScrollDirections.UP)
                register_page.btn_create_account.click()
                time.sleep(3)
                expect(register_page.password_field_description).to_contain(error)
            register_page.back_button.click()


    def test_account_registration_with_email_and_password(self, set_capabilities, setup_logging):
        """
        Verify registration flow with email and password
        """
        Element.set_driver(set_capabilities)
        Element.set_logger(setup_logging)
        android_landing = AndroidLanding()
        android_register = AndroidRegister()
        main_dashboard = AndroidMainDashboard()
        profile_page = AndroidProfile()
        settings_page = AndroidSettingsPage()
        global_contents = Globals(setup_logging)


        with allure.step("Enter Full Name"):
            android_landing.register_button.click()
            full_name = global_contents.generate_random_credentials(6)
            android_register.name_text_field.send_keys(full_name)

        with allure.step("Enter a valid username"):
            username = global_contents.generate_random_credentials(6)
            android_register.username_text_field.send_keys(username)

        with allure.step("Enter a valid unregistered email"):
            email = f"{global_contents.generate_random_credentials(6)}@yopmail.com"
            android_register.email_text_field.send_keys(email)

        with allure.step("Enter a valid password"):
            password = global_contents.generate_random_credentials(8) + "123"
            android_register.password_text_field.send_keys(password)
            Element.swipe_vertical_full_page(ScrollDirections.UP)

        with allure.step("Open country/region picker dropdown"):
            android_register.country_text_field.click()
            expect(android_register.get_register_country_selection_dialogue).to_have(
                values.REGISTER_COUNTRY_PICKER_TITLE
            )

        with allure.step("Search for a country and select it"):
            android_register.sb_search_field.send_keys(values.REGISTER_COUNTRY)
            assert Globals.get_country_by_resource_id(CountryAbbreviation.US).click()
            expect(android_register.country_text_field).to_have(values.REGISTER_COUNTRY)

        with allure.step("Verify marketing messages agreement checkbox and toggle it"):
            expect(android_register.marketing_messages_agreement_check_box).to_be_checked()
            assert android_register.marketing_messages_agreement_check_box.click()
            expect(android_register.marketing_messages_agreement_check_box).not_.to_be_checked()
            Element.swipe_vertical_full_page(ScrollDirections.UP)

        with allure.step("Click on Create account button"):
            android_register.btn_create_account.click()

        with allure.step("Verify Learn Tab is loaded after completion"):
            expect(main_dashboard.learn_tab).to_be_displayed()
            expect(main_dashboard.learn_tab).to_have(values.MAIN_DASHBOARD_LEARN_TAB, ElementAttribute.CONTENT_DESC)

        with allure.step("Goto Profile Tab and verify username and Full name"):
            assert main_dashboard.profile_tab.click()
            expect(profile_page.profile_username).to_have(f"@{username}")
            expect(profile_page.profile_txt_name).to_have(full_name)

        with allure.step("Delete account - Clean up"):
            assert main_dashboard.profile_tab.click()
            assert profile_page.settings_button.click()
            assert settings_page.settings_manage_account_text.click()
            assert profile_page.profile_settings_delete_account.click()
            assert profile_page.profile_settings_password_input.send_keys(password)
            assert profile_page.profile_settings_delete_account_confirm.click()
            assert android_landing.register_button.exists()

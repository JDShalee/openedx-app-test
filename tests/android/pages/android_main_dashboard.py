"""
    Main Dashboard Page Module
"""

from appium.webdriver.common.appiumby import AppiumBy

from framework.element import Element
from tests.android.pages.android_base_page import AndroidBasePage


class AndroidMainDashboard(AndroidBasePage):
    """
    Main Dashboard screen
    """

    def __init__(self):
        super().__init__()
        self._main_dashboard_fragment_discover = Element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().resourceId("org.edx.mobile:id/fragmentDiscover")',
        )
        self._main_dashboard_fragment_learn = Element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().resourceId("org.edx.mobile:id/fragmentLearn")',
        )
        self._main_dashboard_fragment_profile = Element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().resourceId("org.edx.mobile:id/fragmentProfile")',
        )
        self._switcher_label_courses = Element(
            AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Courses")'
        )
        self._switcher_label_program = Element(
            AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Programs")'
        )
        self._learn_icon = Element(AppiumBy.XPATH,
                                   '(//android.widget.ImageView[@resource-id="org.edx.mobile:id/navigation_bar_item_icon_view"])[1]')
        self._discover_icon = Element(AppiumBy.XPATH,
                                      '(//android.widget.ImageView[@resource-id="org.edx.mobile:id/navigation_bar_item_icon_view"])[2]')
        self._profile_icon = Element(AppiumBy.XPATH,
                                     '(//android.widget.ImageView[@resource-id="org.edx.mobile:id/navigation_bar_item_icon_view"])[3]')
        self._learn_text = Element(AppiumBy.ANDROID_UIAUTOMATOR,
                                   'new UiSelector().resourceId("org.edx.mobile:id/navigation_bar_item_large_label_view")')
        self._discover_text = Element(AppiumBy.ANDROID_UIAUTOMATOR,
                                      'new UiSelector().text("Discover")')
        self._profile_text = Element(AppiumBy.ANDROID_UIAUTOMATOR,
                                     'new UiSelector().text("Profile")')
        self._learn_title = Element(AppiumBy.XPATH,
                                    '(//android.widget.TextView[@text="Learn"])[1]')
        self._primary_course = Element(AppiumBy.XPATH,
                                       '//android.widget.ScrollView/android.view.View[1]/android.view.View')
        self._view_all_course_link= Element(AppiumBy.ANDROID_UIAUTOMATOR,
                                            'new UiSelector().textContains("View All My Courses ")')
        self._discover_title = Element(AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Explore the catalog")')
        self._profile_title = Element(AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("Profile").instance(0)')
        self._course_carousel = Element(AppiumBy.XPATH,
        '//android.widget.ScrollView/android.view.View[3]')
        self._view_all_filter_card = Element(AppiumBy.ANDROID_UIAUTOMATOR,
        'new UiSelector().text("View All")')


    @property
    def discover_tab(self) -> Element:
        """Get discover tab

        Returns:
            Element: sign in description element
        """

        return self._main_dashboard_fragment_discover.find()

    @property
    def learn_tab(self) -> Element:
        """Get learn tab

        Returns:
            Element: learn fragment element
        """

        return self._main_dashboard_fragment_learn

    @property
    def profile_tab(self) -> Element:
        """Get profile tab

        Returns:
            Element: profile fragment element
        """

        return self._main_dashboard_fragment_profile

    @property
    def switcher_label_courses(self) -> Element:
        """Get profile tab

        Returns:
            Element: profile fragment element
        """

        return self._switcher_label_courses

    @property
    def switcher_label_programs(self) -> Element:
        """Get profile tab

        Returns:
            Element: profile fragment element
        """

        return self._switcher_label_program

    @property
    def learn_icon(self) -> Element:
        """Gets learn icon"""
        return self._learn_icon

    @property
    def discover_icon(self) -> Element:
        """Get Discover icon"""
        return self._discover_icon

    @property
    def profile_icon(self) -> Element:
        """Get Profile icon"""
        return self._profile_icon

    @property
    def learn_text(self) -> Element:
        """Get learn text"""
        return self._learn_text

    @property
    def discover_text(self) -> Element:
        """Get Discover text"""
        return  self._discover_text

    @property
    def profile_text(self) -> Element:
        """Get Profile text"""
        return self._profile_text

    @property
    def learn_title(self) -> Element:
        """Get learn title"""
        return self._learn_title

    @property
    def primary_course(self) -> Element:
        """Open primary course"""
        return self._primary_course

    @property
    def view_all_course_link(self):
        """View all courses screen"""
        return self._view_all_course_link

    @property
    def discover_title(self) -> Element:
        """Fetch Discover title"""
        return self._discover_title

    @property
    def profile_title(self) -> Element:
        """Fetch Profile title"""
        return self._profile_title

    @property
    def course_carousel(self) -> Element:
        """Return course bar"""
        return  self._course_carousel

    @property
    def view_all_filter_card(self) -> Element:
        """View all filter card"""
        return self._view_all_filter_card


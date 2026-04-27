import allure
import pytest


@allure.feature("GreenCity Events")
class TestEventsPage:
    @allure.story("Filter by Past events")
    @allure.title("TC1: Verify filter by Past events")
    def test_tc1_verify_filter_by_past_events(self, events_page):
        events_page.save_step_screenshot("tc1_step_before_actions")
        events_page.apply_past_filter()
        events_page.scroll_down_and_up()
        events_page.save_step_screenshot("tc1_step_after_scroll")

        events_page.filter_panel.assert_past_chip_visible()
        counter_text = events_page.filter_panel.get_counter_text()
        assert len(counter_text) > 0, "Events counter text is empty."

    @allure.story("Reset Past filter")
    @allure.title("TC2: Verify reset Past events filter")
    def test_tc2_verify_reset_past_events_filter(self, events_page):
        events_page.save_step_screenshot("tc2_step_before_actions")
        events_page.apply_past_filter()
        events_page.save_step_screenshot("tc2_after_apply_past")

        events_page.filter_panel.assert_past_chip_visible()
        counter_with_past = events_page.filter_panel.get_counter_text()
        assert len(counter_with_past) > 0, "Counter should be visible with Past filter."

        events_page.filter_panel.close_past_chip()
        events_page.scroll_down_and_up()
        events_page.save_step_screenshot("tc2_after_reset")

        events_page.filter_panel.assert_past_chip_removed()
        counter_after = events_page.filter_panel.get_counter_text()
        assert len(counter_after) > 0, "Counter should still show items after reset."
        assert counter_after != counter_with_past, "Counter text should change after reset."

    @allure.story("Switch list and card views")
    @allure.title("TC3: Verify change view between list and card layout")
    def test_tc3_verify_change_view_between_card_and_list_layout(self, events_page):
        events_page.event_card.wait_for_events_area()
        url_before = events_page.driver.current_url

        events_page.set_list_view()
        events_page.event_card.assert_list_layout_active()
        events_page.scroll_down_and_up()
        events_page.event_card.assert_list_layout_active()

        events_page.set_card_view()
        events_page.event_card.assert_card_layout_active()
        events_page.scroll_down_and_up()
        events_page.event_card.assert_card_layout_active()

        assert (
            events_page.driver.current_url.split("#")[0] == url_before.split("#")[0]
        ), "Page origin should stay the same."

    @allure.story("Search nonexistent query")
    @allure.title("TC4: Search non-existing value")
    @pytest.mark.smoke
    def test_tc4_search_non_existing_value(self, events_page):
        events_page.event_card.wait_for_events_area()
        events_page.search_for("-12!@#$%^&*")
        events_page.save_step_screenshot("tc4_after_typing")

        events_page.assert_empty_message()
        events_page.assert_zero_counter()

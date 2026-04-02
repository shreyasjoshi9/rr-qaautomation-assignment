from utilities.logger import logger

def test_pagination_navigation(page):
    logger.info("Opening homepage for pagination test")
    page.goto("https://tmdb-discover.surge.sh/")
    page_number = 1
    page_limit = 20

    for item in range(page_limit):

        current_page = page.locator("li.selected a").inner_text()

        next_button = page.locator("a[rel='next']")

        next_button.focus()
        page.keyboard.press("Enter")

        page.wait_for_timeout(500)

        new_page = page.locator("li.selected a").inner_text()

        assert int(new_page) == int(current_page) + 1

        logger.info("Navigated from page %s to %s" % (current_page, new_page))

        page_number += 1

def test_pagination_detect_error_on_invalid_pages(page):
    logger.info("Opening homepage for pagination test")
    page.goto("https://tmdb-discover.surge.sh/")
    error_detected = False
    page_number = 1
    page_limit = 50

    for page_num in range(page_limit):
        next_button = page.locator("a[rel='next']")

        next_button.focus()
        page.keyboard.press("Enter")

        page.locator("p.font-bold").first.wait_for()

        page_number += 1

        if page.locator("text=Something went wrong").is_visible():
            error_detected = True
            logger.info("Error detected on page: %s" % page_number)

            retry_button = page.locator("button:has-text('Retry')")
            assert retry_button.is_visible()

            break

    if not error_detected:
        logger.info("Pagination error not observed within %s pages" % page_limit)

def test_pagination_last_pages_behavior(page):
    logger.info("Opening Website")
    page.goto("https://tmdb-discover.surge.sh/")

    logger.info("Waiting for pagination to load")
    page.locator("a[aria-current='page']").wait_for()

    logger.info("Fetching all visible page numbers")
    page_numbers = page.locator("a[aria-label^='Page']")
    count = page_numbers.count()

    logger.info("Total visible page elements: %s" % count)

    last_page = page_numbers.nth(count - 1).inner_text()
    logger.info("Last visible page identified as: %s" % last_page)

    logger.info("Clicking on last visible page")
    page_numbers.nth(count - 1).click()

    page.wait_for_timeout(500)

    logger.info("Checking page state after navigation")

    current_page_locator = page.locator("a[aria-current='page']")
    error_locator = page.locator("text=Something went wrong")

    if current_page_locator.count() > 0:
        current_page = current_page_locator.inner_text()
        logger.info("Current page after navigation: %s" % current_page)

        assert current_page == last_page
        logger.info("Successfully navigated to last page")

    elif error_locator.is_visible():
        logger.info("Error message displayed after navigating to last page")
        assert True

    else:
        logger.info("Pagination UI not visible, checking fallback condition")

        condition = page.locator("ul").count() == 0 or error_locator.is_visible()
        logger.info("Fallback condition result: %s" % condition)

        assert condition
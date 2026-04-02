from utilities.logger import logger

def test_homepage_load(page):
    logger.info("Opening homepage")
    page.goto("https://tmdb-discover.surge.sh/")
    logger.info("Page loaded successfully")

    # Validate page title or key element
    assert "Discover" in page.title()

    logger.info("Homepage loaded successfully")
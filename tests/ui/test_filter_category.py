from utilities.logger import logger


# def test_filter_popular_category(page):
#     logger.info("Opening website")
#     page.goto("https://tmdb-discover.surge.sh/")
#     logger.info("Homepage loaded")
#
#     logger.info("Clicking on 'Popular' filter")
#     page.click("text=Popular")
#
#     titles = page.locator("p.font-bold").all_text_contents()
#     logger.info("Fetched %s movie titles for 'Popular' filter" % len(titles))
#
#     if len(titles) > 0:
#         logger.info("First movie title: %s" % titles[0])
#
#     assert len(titles) > 0
#
#
# def test_filter_popular_changes_results(page):
#     logger.info("Opening website")
#     page.goto("https://tmdb-discover.surge.sh/")
#     logger.info("Homepage loaded")
#
#     logger.info("Clicking on 'Top Rated' filter")
#     page.click("text=Top Rated")
#
#     top_rated_titles = page.locator("p.font-bold").all_text_contents()
#     logger.info("Fetched %s titles for 'Top Rated'" % len(top_rated_titles))
#
#     if len(top_rated_titles) > 0:
#         logger.info("Top Rated first movie: %s" % top_rated_titles[0])
#
#     logger.info("Clicking on 'Popular' filter")
#     page.click("text=Popular")
#
#     popular_titles = page.locator("p.font-bold").all_text_contents()
#     logger.info("Fetched %s titles for 'Popular'" % len(popular_titles))
#
#     if len(popular_titles) > 0:
#         logger.info("Popular first movie: %s" % popular_titles[0])
#
#     logger.info("Validating results")
#     assert len(popular_titles) > 0
#     assert top_rated_titles != popular_titles
#
#     logger.info("Test passed: Popular and Top Rated results are different")

def test_filter_trending(page):
    logger.info("Opening website")
    page.goto("https://tmdb-discover.surge.sh/")

    logger.info("Clicking Trending filter")
    page.click("text=Trend")

    titles = page.locator("p.font-bold").all_text_contents()
    logger.info("Number of titles in Trending: %s" % len(titles))

    assert len(titles) > 0

def test_filter_newest(page):
    logger.info("Opening website")
    page.goto("https://tmdb-discover.surge.sh/")

    logger.info("Clicking Newest filter")
    page.click("text=Newest")

    titles = page.locator("p.font-bold").all_text_contents()
    logger.info("Number of titles in Newest: %s" % len(titles))

    assert len(titles) > 0
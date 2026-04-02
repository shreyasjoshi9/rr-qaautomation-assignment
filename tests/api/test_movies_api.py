from utilities.logger import logger


# def test_movies_api(page):
#     responses = []
#
#     def save_response(response):
#         logger.info("Captured response: %s" % response.url)
#         responses.append(response)
#
#     page.on("response", save_response)
#
#     logger.info("Opening website")
#     page.goto("https://tmdb-discover.surge.sh/")
#
#     page.wait_for_timeout(3000)
#
#     logger.info("Total responses captured: %s" % len(responses))
#
#     for response in responses:
#         try:
#             content_type = response.headers.get("content-type", "")
#
#             logger.info("Checking response: %s" % response.url)
#             logger.info("Status: %s" % response.status)
#             logger.info("Content-Type: %s" % content_type)
#
#             if "application/json" in content_type and response.status == 200:
#                 logger.info("Valid API found: %s" % response.url)
#
#                 data = response.json()
#
#                 logger.info("API data keys: %s" % list(data.keys()))
#
#                 assert isinstance(data, dict)
#                 return
#
#         except Exception as e:
#             logger.info("Skipping response due to error")
#             continue
#
#     assert False, "No valid API response found"

def test_movies_api_unauthorized():
    import requests

    url = "https://api.themoviedb.org/3/discover/movie"

    response = requests.get(url)

    assert response.status_code == 401
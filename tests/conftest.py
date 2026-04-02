import pytest
import allure
from utilities.logger import logger


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1920, "height": 1080}
    }


@pytest.fixture(autouse=True)
def setup_page(page, request):

    if "api" not in request.node.nodeid:
        page.goto("https://tmdb-discover.surge.sh/")
        page.evaluate("document.body.style.zoom='80%'")

    yield


@pytest.fixture(autouse=True)
def log_test_start_end(request):
    test_name = request.node.name

    logger.info("\n" + "=" * 60)
    logger.info("========== START TEST: %s ==========" % test_name)
    logger.info("=" * 60)

    yield

    logger.info("\n" + "=" * 60)
    logger.info("========== END TEST: %s ==========" % test_name)
    logger.info("=" * 60)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    page = item.funcargs.get("page", None)

    if page and report.when == "call":
        allure.attach(
            page.screenshot(),
            name="Screenshot - %s" % report.outcome,
            attachment_type=allure.attachment_type.PNG
        )


@pytest.fixture(autouse=True)
def attach_before_after(page):

    yield

    allure.attach(
        page.screenshot(),
        name="After Test",
        attachment_type=allure.attachment_type.PNG
    )
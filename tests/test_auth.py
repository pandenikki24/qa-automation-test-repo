import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright, expect
from utils.logger import setup_logger

load_dotenv()
logger = setup_logger()

TEST_USERNAME = os.getenv("TEST_USERNAME")
TEST_TOKEN = os.getenv("TEST_TOKEN")

@pytest.mark.auth
def test_github_login_flow():
    logger.info("Starting GitHub login flow test")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        logger.info("Navigating to GitHub login page")
        page.goto("https://github.com/login")

        logger.info("Entering login credentials")
        page.fill("[name='login']", TEST_USERNAME)
        page.fill("[name='password']", TEST_TOKEN)

        logger.info("Submitting login form")
        page.click("[name='commit']")

        logger.info("Verifying successful login")
        expect(page.locator("[aria-label='View profile and more']")).to_be_visible()

        logger.info("Login flow test completed successfully")
        browser.close()

def test_session_persistence():
    logger.info("Session persistence test not implemented yet")
    pass

def test_logout_flow():
    logger.info("Logout flow test not implemented yet")
    pass
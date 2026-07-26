import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def playwright_instance():
    with sync_playwright() as p:
        yield p

@pytest.fixture(scope="session")
def browser(playwright_instance):
    # Set headless=False jika ingin melihat browser bergerak secara visual
    browser = playwright_instance.chromium.launch(headless=False)
    yield browser
    browser.close()

@pytest.fixture
def page(browser):
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture
def mobile_page(browser):
    # Simulasi resolusi mobile 360x640 sesuai Test Case TC-03
    context = browser.new_context(
        viewport={'width': 360, 'height': 640},
        user_agent='Mozilla/5.0 (Linux; Android 10; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Mobile Safari/537.36'
    )
    page = context.new_page()
    yield page
    context.close()
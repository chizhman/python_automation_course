import os

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def pytest_addoption(parser):
    parser.addoption("--browser", default="chrome")
    parser.addoption("--url", default="http://localhost:8081/")

@pytest.fixture
def browser(request):
    browser_name = request.config.getoption("--browser")

    if browser_name == "chrome":
        browser = webdriver.Chrome()
    elif browser_name == "firefox":
        browser = webdriver.Firefox()
    else:
        raise ValueError("Unknown browser %s" % browser_name)

    yield browser
    browser.quit()

@pytest.fixture
def url(request):
    return request.config.getoption("--url")

@pytest.fixture
def wait(browser):
    return WebDriverWait(browser, 5)

@pytest.fixture
def accessories_button(browser, wait, url):
    browser.get(url)
    return wait.until(EC.visibility_of_element_located((By.ID, "category-6")))

@pytest.fixture
def credentials_for_login():
    email = os.getenv("EMAIL")
    passwd = os.getenv("PASSWORD")
    return {"email":email, "passwd":passwd}



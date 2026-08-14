from selenium import webdriver
import pytest
  


@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get("https://www.automationexercise.com/login")
    driver.maximize_window()
    print(" Url open...")

    yield driver 
    driver.quit()
    print("browser close...")
    
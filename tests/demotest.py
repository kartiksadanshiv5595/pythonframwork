from selenium import webdriver
import pytest


driver = webdriver.Chrome()
driver.get("https://www.facebook.com")
driver.find
driver.maximize_window()
print("test pass")
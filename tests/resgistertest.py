from pages.resisterpage import Registerpage
import time

def test_resister(driver):
    #driver.get("https://www.automationexercise.com/login")

    new_register = Registerpage(driver)
    new_register.enter_username("kartiksadanshiv@yopmail.com")
    new_register.enter_email("kartik@yopmail.com")
    time.sleep(5)
    new_register.click_button()


    
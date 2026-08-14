
from selenium.webdriver.common.by import By

class loginpage:

    #add locators
    USERNAME  = (By.XPATH,"//input[@data-qa='login-email']")
    PASSWORD = (By.XPATH,"//input[@placeholder='Password']")
    LOGIN_BTN = (By.XPATH,"//button[normalize-space()='Login']")

     #create constructer 
    def __init__(self, driver):
        self.driver= driver

    # add actions 
    def enter_Username(self, username):
        self.driver.find_element(*self.USERNAME).send_keys(username)

    def enter_password(self, password):
        self.driver.find_element(*self.PASSWORD).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.LOGIN_BTN).click()
        print("login done....")

                


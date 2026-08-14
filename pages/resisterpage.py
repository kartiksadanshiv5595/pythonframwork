
from selenium.webdriver.common.by import By

class Registerpage:
    USERNAME = (By.XPATH,"//input[@placeholder='Name']")
    EMAIL =(By.XPATH,"//input[@data-qa='signup-email']")
    SUBMIT_BTN= (By.XPATH,"//button[normalize-space()='Signup']")

    def __init__(self, driver):
        self.driver= driver

    def enter_username(self, username):
        self.driver.find_element(*self.USERNAME).send_keys(username)

    def enter_email(self, email):
        self.driver.find_element(*self.EMAIL).send_keys(email)
        
    def click_button(self):
        self.driver.find_element(*self.SUBMIT_BTN).click();  
        print("registartion done...")      
    
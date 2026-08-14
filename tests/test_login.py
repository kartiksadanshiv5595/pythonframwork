from pages.logpage import loginpage


# functiona name start with "test" which is identify by pytest and assume it is a test case
def test_login(driver):
    loginuser = loginpage(driver)
    loginuser.enter_Username("ganesh@yopmail.com")
    loginuser.enter_password("ganesh@123")
    loginuser.click_login
    




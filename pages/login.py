
from utils.screenshot import takeScreenshot


class login:
   def __init__(self, page):
       self.page = page
       
       self.cookieAccept = page.locator('//button[contains(., "Accept all")]')
       self.loginHover = page.locator('(//span[text()="Log in"])[2]')
       self.loginButton = page.locator('(//button[@class="sf-button"])[2]')
       self.email = page.locator('//input[@type="email"]')
       self.password = page.locator('//input[@type="password"]')
       self.submitBtn = page.locator('//input[@id="btn_login"]')
       self.yourDetails = page.locator('//a[contains(., "jouw gegevens")]')
       
   def loginToApp(self):
       self.cookieAccept.wait_for(state="visible")
       self.cookieAccept.click()
       self.loginHover.hover()
       self.loginButton.click()
       self.email.fill("sandhyajjtesting@gmail.com")
       self.password.fill("testing@1234")
       self.page.wait_for_load_state("networkidle")
       self.submitBtn.click(force=True)
       takeScreenshot(self.page, self.yourDetails, "login")
    #    self.page.wait_for_timeout(3000)
       
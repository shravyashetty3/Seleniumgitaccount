from selenium import webdriver
import time
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get('https://www.saucedemo.com/')
time.sleep(2)
driver.find_element("id","user-name").send_keys("standard_user")
time.sleep(2)
driver.find_element("id","password").send_keys("secret_sauce")
time.sleep(2)
driver.find_element("id","login-button").click()


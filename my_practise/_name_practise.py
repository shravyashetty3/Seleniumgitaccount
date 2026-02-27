import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://www.saucedemo.com")
time.sleep(2)
driver.find_element('name','user-name').send_keys("standard_user")
driver.find_element('name','password').send_keys("secret_sauce")
time.sleep(1)
driver.find_element('name','login-button').click()
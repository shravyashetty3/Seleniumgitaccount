import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://demowebshop.tricentis.com/")
time.sleep(2)
driver.find_element('link text','Books.').click()
driver.findelement('link text','Electronics.').click()

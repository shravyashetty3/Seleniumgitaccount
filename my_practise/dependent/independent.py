import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts=opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://www.iforex.in/tools/live-rates")
time.sleep(2)
sell_price=driver.find_element('xpath','(//DIV[text()="Gold"]/../..//span)[1]')
print(sell_price.text)
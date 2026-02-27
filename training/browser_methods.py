import time

from selenium import webdriver

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)

## launch the application
driver.get("https://www.myntra.com/")
time.sleep(2)

## maximize the window
driver.maximize_window()
time.sleep(2)

## minimize the window
driver.minimize_window()
time.sleep(2)

## maximize the window
driver.maximize_window()
time.sleep(2)

## To go back
driver.back()
time.sleep(2)

## To go to next page
driver.forward()
time.sleep(2)

## To refresh
driver.refresh()















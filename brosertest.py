import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://www.myntra.com/?utm_source=dms_google&utm_medium=dms_searchbrand_cpc&utm_campaign=dms_google_searchbrand_cpc_Search_Brand_Myntra_Brand_India_BM_TROAS_SOK_New&gad_source=1&gad_campaignid=20443628324&gbraid=0AAAAADoxBh6i26EAsHigybeDq7jTepMAQ&gclid=Cj0KCQiAsY3LBhCwARIsAF6O6XgvG3D6x3rLgHEsKtwbLjhW7aodwHrsjXU2XiaTKpirvNlqg7eLDrsaArJIEALw_wcB")
driver.maximize_window()
time.sleep(2)
#driver.minimize_window()
#time.sleep(2)
#driver.maximize_window()
#time.sleep(2)
#driver.back()
#time.sleep(2)
#driver.forward()
#time.sleep(2)
#driver.refresh()
driver.save_screenshot(r'C:\Users\alvak\PycharmProjects\Selenium_training\screenshot\myntass.png')


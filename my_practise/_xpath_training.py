# from selenium import webdriver
# opts=webdriver.ChromeOptions()
# opts=opts.add_experimental_option("detach",True)
# driver=webdriver.Chrome(opts)
# driver.get("https://www.myntra.com/?utm_source=dms_google&utm_medium=dms_searchbrand_cpc&utm_campaign=dms_google_searchbrand_cpc_Search_Brand_Myntra_Brand_India_BM_TROAS_SOK_New&gad_source=1&gad_campaignid=20443628324&gbraid=0AAAAADoxBh4bCIaVZYIAsKuG-9W76bQTK&gclid=CjwKCAiAybfLBhAjEiwAI0mBBoqsQy4McF8QeygfP5cD7MBfsTopkI7wy3_FZ55trmxlFC23145BmhoCRHkQAvD_BwE")
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Men"]').click()
# time.sleep(2)
# driver.find_element('xpath','//a[text()="Women"]').click()
# time.sleep(2)

#-----------------------------------------------
import time
from selenium import webdriver
opts=webdriver.ChromeOptions()
opts=opts.add_experimental_option("detach",True)
driver=webdriver.Chrome(opts)
driver.get("https://www.kushals.com/")
time.sleep(2)
driver.find_element('xpath','//a[contains(text(),"Necklaces")]').click()
time.sleep(2)

import time
from selenium import webdriver
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
driver = webdriver.Chrome(opts)
driver.get("https://www.myntra.com/?utm_source=dms_google&utm_medium=dms_searchbrand_cpc&utm_campaign=dms_google_searchbrand_cpc_Search_Brand_Myntra_Brand_India_BM_TROAS_SOK_New&gad_source=1&gad_campaignid=20443628324&gbraid=0AAAAADoxBh4bCIaVZYIAsKuG-9W76bQTK&gclid=CjwKCAiAybfLBhAjEiwAI0mBBoqsQy4McF8QeygfP5cD7MBfsTopkI7wy3_FZ55trmxlFC23145BmhoCRHkQAvD_BwE")
time.sleep(2)
driver.find_element('xpath','//input[@placeholder="Search for products, brands and more"]').send_keys("Adidas")
time.sleep(2)
search_items=driver.find_elements('xpath','//div[@class=' desktop-autoSuggest desktop-showContent']//li')
time.sleep(2)
search_items[4].click()
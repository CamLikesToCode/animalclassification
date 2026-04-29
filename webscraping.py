from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import main
import test
import time
import shutil
import os
import urllib.request

if os.path.exists("dataset/success"):
    shutil.rmtree("dataset/success")
if os.path.exists("dataset/failure"):
    shutil.rmtree("dataset/failure")

# Create a fresh, empty folder
os.makedirs("dataset/success")
os.makedirs("dataset/failure")

# 1. Initialize the Chrome Driver
# (Selenium Manager handles the driver setup automatically)

def RunProject(imageType, location):
    
    driver = webdriver.Chrome()

    wait = WebDriverWait(driver, 10)

    # 2. Open a website
    driver.get("https://www.pixabay.com")


    # 3. Find the search box element using its Name attribute
    # In Google, the search bar's name is usually 'q'
    for i in range(3):
        try:
            search_bar = wait.until(EC.element_to_be_clickable((By.NAME, "search")))
            search_bar.clear()  # clear in case there's text already
            search_bar.send_keys(imageType)
            search_bar.send_keys(Keys.RETURN)
            break  # success
        except Exception as e:
            print(f"Retrying search bar due to error: {e}")
            time.sleep(1)

    #image_container = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@id='app']/div[1]/div/div[2]/div[3]/div/div")))

    time.sleep(2)
    elements = driver.find_elements(By.XPATH, "//img")
    image_urls = [img.get_attribute('src') for img in elements if img.get_attribute('src')]

    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}


    for url in image_urls:
        if url[-4:] == ".jpg" and "https://cdn.pixabay.com/user" not in url:
            print(url)

            try:
            # Use urlretrieve to download the image and save it
                request = urllib.request.Request(url, headers=headers)
                print(f"Image downloaded successfully as {url}!")
            
            except Exception as e:
                print(f"An error occurred: {e}")
            
            with urllib.request.urlopen(request) as response:
            
                with open(location +  url.split("/")[-1], "wb") as f:
                    f.write(response.read())

    driver.quit()




    #image xpath: //*[@id="app"]/div[1]/div/div[2]/div[3]/div/div/div[1]/div[1]/div/div/a/img


    #Holds all columns of images
    #//*[@id="app"]/div[1]/div/div[2]/div[3]/div/div

'''
RunProject("dogs", "dataset/success/")
RunProject("trees", "dataset/failure/")
main.RunMain()
'''
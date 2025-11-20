from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time
import csv


chrome_options=Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
chrome_options.page_load_strategy = "eager"
driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()),options=chrome_options)

url="" #url here

driver.get(url)
time.sleep(10)
previous_height = driver.execute_script("return document.body.scrollHeight")
i=0
while True and i<50:
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)  # Wait for new content to load
    new_height = driver.execute_script("return document.body.scrollHeight")
    
    if new_height == previous_height:  # Stop if no new content loads
        break
    previous_height = new_height
    i+=1
soup=BeautifulSoup(driver.page_source,'html.parser')

stories=soup.find_all("div",class_="browse-story-item")
keywords=["avengers","crossovers","time travel","spiderman","got","crossover","alternate universe"]
datalist=[]

for story in stories:
    content=story.find("div",class_="content")
    title_tag= content.find("a",class_="title meta on-story-preview")
    title=title_tag.text.strip() if title_tag else "NO TITLE"
    link=""+title_tag["href"] if title_tag else "NO LINK"  #using link here
    description=content.find("div",class_="description")
    if description:
        des=description.text.strip()
    else:
        des="NO DESCRIPTION"
    if any(word.lower() in des.lower() for word in keywords):
        datalist.append({"Title": title, "Link": link, "Description": des})
        print("TITLE: ",title)
        print("LINK: ", link)
        print("DESCRIPTION:- ",des)
        print("_________________________________________________")

csv_filename = "wattpad_stories.csv"
with open(csv_filename, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["Title", "Link", "Description"])
    writer.writeheader()
    writer.writerows(datalist)    
    
    
driver.quit()    
    

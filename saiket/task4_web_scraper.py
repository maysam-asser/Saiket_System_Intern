import requests
from bs4 import BeautifulSoup

def scrape_headlines(url, tag):
  try:
    #fetch the web page
    print(" Fetching data from:", url)
    response = requests.get(url)
    # raising error for bad response
    response.raise_for_status()  

    # parse HTML
    soup=BeautifulSoup(response.text,'html.parser')

    # extract headlines
    print("\n Headlines found:\n")
    headlines=soup.find_all(tag) 
    count=0

    for h in headlines:
      title=h.get_text().strip()
      if title:
         count+=1
         print(f"{count}. {title}")

    if count==0:
       print(f" No headlines found with <{tag}> tags. Try different tag.")

  except requests.exceptions.RequestException as e:
     print("Error fetching the URL:",e)
  except Exception as err:
     print(" An unexpected error occurred:",err)


print(" Simple News Headline Scraper")
site = input("Enter a news website URL : ")
tag = input("Enter the heading tag to search for : h1, h2, h3: ")

scrape_headlines(site, tag)    

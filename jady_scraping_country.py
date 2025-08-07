from bs4 import BeautifulSoup
import requests
import re
import sys
import mysql.connector

def add_informations(coun,cap,pop,area):
  sys.stdout.reconfigure(encoding='utf-8')
  try:
    mys=mysql.connector.connect(
        user='mahdi',
        host='localhost',
        password='MahdiAttarzade2002',
        database='countries')
    cur=mys.cursor()
    que=('INSERT INTO country_informations(country,capital,population,area)VALUES(%s,%s,%s,%s)')
    val=coun,cap,pop,area
    cur.execute(que,val)
    mys.commit()
  except mysql.connector.Error as err:

     print(f'ERROR :{err}')  
  finally:
     mys.close()  
    
def extract_data(coun_info):
    country_name = coun_info.find('h3', class_='country-name')
    country_capital=coun_info.find('span',class_='country-capital')
    country_pop=coun_info.find('span',class_='country-population')
    country_area=coun_info.find('span',class_='country-area')

    country = country_name.get_text(strip=True) if country_name else 'Unknown'
    capital = country_capital.get_text(strip=True) if country_capital else 'Unknown'
    population=country_pop.get_text(strip=True)if country_capital else 'Unknown'
    area=country_area.get_text(strip=True)if country_area else 'Unknown'
    return country,capital,population,area

    
#request to get a site
re=requests.get('https://www.scrapethissite.com/pages/simple/')
re=re.text
soup=BeautifulSoup(re,'html.parser')
findall_countries=soup.find_all('div',class_='col-md-4 country')
limitid_countries=findall_countries[:20]
for information in limitid_countries:
    country,capital,population,area=extract_data(information)
    add_informations(country,capital,population,area)




   

           
  
    
    
   


    
 
        


    





   

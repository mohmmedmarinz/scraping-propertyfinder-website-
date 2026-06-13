import pandas as pd 
import httpx
from bs4 import BeautifulSoup
import time
base_url = "https://www.propertyfinder.eg"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"}

links = []
houses = []
for x in range (1,11) :
    try :
        url = f"{base_url}/en/new-projects?page={x}&l=2254"
        page = httpx.get(url,headers=headers).content
        soup =BeautifulSoup(page,'lxml')
        homes = soup.find_all('li',class_= "styles_desktop_body__item__IrhDP")
        for home in homes :
            links.append(home.find('a',href = True)['href'])
    except:
        print ("في خطأفي  جلب الصفحه ")
# كان في خطا عملت لوب جوا لوب بي انو بديت اعيد قرايه الروابط من البدايه  في كلو لفه 
for link in links :
    try :
        r = httpx.get(base_url+link,headers=headers,timeout = 20).content
        s = BeautifulSoup(r,'lxml')
        name = s.find('h1').text
    except :
        print ("فشل تحميل الصفحه دي ")
    try :
        price = s.find('p',class_ = 'styles_intro__price__cd2I_').text
    except :
        price = "NOt found"
    try :
        location = s.find('button',class_ = "button-module_button__06uQ8 styles_key-info__value__Qo_pR button-module_button-theme__Rziix button-module_button-theme--link__-A5Ol button-module_button-size--default__fQcem").text
    except :
        location = 'NOT found'
    house = {
        'name' : name,
        'price' :price,
        'location' :location,
    }
    houses.append(house)
    print (house)
    time.sleep(1)
if houses :
  df = pd.DataFrame(houses)
  df.to_excel('hous.xlsx',index = False)
  print (f"تم حفظ {len(houses)} عقار في ملف hous.xlsx ")
else :
    print ("لم يت العثور على بيانات لحفظها")
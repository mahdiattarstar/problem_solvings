from bs4 import BeautifulSoup
import requests

# ارسال درخواست به URL
r = requests.get('https://divar.ir/s/tehran')
r = r.text

# تجزیه HTML
soup = BeautifulSoup(r,'html.parser')

# یافتن تمام المان‌های <h2>
findal = soup.find_all('h2',attrs={'kt-post-card__description'})
for i in findal:
    text=i.get_text(strip=True)
    if "توافقی" in text:
        print(text)


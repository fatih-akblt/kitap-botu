import requests
from bs4 import BeautifulSoup

url = "http://books.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.content, "html.parser")

print("Bağlantı Başarılı! Veriler çekiliyor...\n")

kitaplar = soup.find_all("article", class_="product_pod")

for kitap in kitaplar:
    ad = kitap.h3.a["title"]

    fiyat = kitap.find("p", class_="price_color").text

    print(f"📖 Kitap: {ad}")
    print(f"💰 Fiyat: {fiyat}")
    print("-" * 30)

print(f"\nToplam {len(kitaplar)} adet kitap bulundu.")

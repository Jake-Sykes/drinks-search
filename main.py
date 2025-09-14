import requests
from bs4 import BeautifulSoup

for page in range(1, 10):
    url = f"https://www.aldi.co.uk/products/alcohol/k/1588161416978055?page={page}"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, "html.parser")
        
        product_names = soup.find_all(class_="product-tile__name")
        product_price = soup.find_all(class_="base-price__regular")
        
        for num in range(0, len(product_names)):
            print(f"{product_names[num].get_text(strip=True)}, {product_price[num].get_text(strip=True)}")

    else:
        print(f"Failed to retrieve the page. Status code: {response.status_code}")

import requests
from bs4 import BeautifulSoup
from urllib.parse import quote


def scrape_products(search_term):
    url = (
        "https://mdcomputers.in/"
        "?route=product/search&search=" + quote(search_term)
    )

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    products = []

    # MDComputers product cards
    for product in soup.select(".product-layout"):
        name_tag = product.select_one(".name a")
        price_tag = product.select_one(".price")
        
        if not name_tag:
            continue

        name = name_tag.get_text(" ", strip=True)
        product_url = name_tag.get("href", "")
        price = price_tag.get_text(" ", strip=True) if price_tag else "N/A"

        products.append({
            "name": name,
            "price": price,
            "url": product_url
        })

    return products


if __name__ == "__main__":
    search_term = input("Enter product to search: ")

    try:
        products = scrape_products(search_term)

        if not products:
            print("\nNo products found.")
        else:
            print(f"\nProducts found for: {search_term}\n")

            for i, product in enumerate(products, start=1):
                print(f"{i}. {product['name']}")
                print(f"   Price: {product['price']}")
                print(f"   URL: {product['url']}")
                print("-" * 60)

    except requests.RequestException as error:
        print("Error while accessing MDComputers:", error)

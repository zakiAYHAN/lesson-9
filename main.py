import requests

response = requests.get("https://httpbin.org/get")
print(response.content)

response = requests.post("https://httpbin.org/post", data="Test data", headers={"h1": "Test Title"})
print(response.text)

def get_coin_price(coin):
    coin = coin.upper().replace(" ", "")


    url = f"https://api.binance.com/api/v3/exchangeInfo?symbol={coin}"

    headers = {
        "User-Agent": "Mozilla/5.0",
        "Accept": "application/json"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return "False coin name or API is blocked"
    print(response)
    data = response.json()

    try:

        price_url = f"https://api.binance.com/api/v3/ticker/price?symbol={coin}"
        price_data = requests.get(price_url).json()
        return price_data["price"]
    except:
        return "Cannot find coin."

coin = input("Enter the coin name (Example: BTCUSDT): ")
result = get_coin_price(coin)
print("\nResult:", result)

data = {
    "username": "Sevil",
    "password": "12345"
}
response = requests.post("https://httpbin.org/post", data=data)
print(response.text)

import requests

BASE_URL = "https://api.coingecko.com/api/v3/coins/markets"


def get_crypto_data(coin_name):
    parameters = {
        "vs_currency": "usd",
        "ids": coin_name.lower()
    }

    try:
        response = requests.get(BASE_URL, params=parameters)

        if response.status_code == 200:
            data = response.json()

            if data:
                return data[0]
            else:
                return None
        else:
            return None

    except requests.exceptions.RequestException:
        return None

def display_crypto_info(data):
    print("\n" + "=" * 45)
    print("        CRYPTO PRICE TRACKER")
    print("=" * 45)

    print(f"🪙 Name           : {data['name']}")
    print(f"💰 Current Price  : ${data['current_price']}")
    print(f"📈 24h Change     : {data['price_change_percentage_24h']:.2f}%")
    print(f"🏆 Market Rank    : #{data['market_cap_rank']}")
    print(f"💵 Market Cap     : ${data['market_cap']:,}")
    print(f"📊 24h Volume     : ${data['total_volume']:,}")

    print("=" * 45)

def main():
    print("=" * 45)
    print("        CRYPTO PRICE TRACKER")
    print("=" * 45)

    coin_name = input("Enter Cryptocurrency Name: ")

    crypto = get_crypto_data(coin_name)

    if crypto:
        display_crypto_info(crypto)
    else:
        print("\n❌ Cryptocurrency not found or unable to fetch data.")
    
if __name__ == "__main__":
    main()
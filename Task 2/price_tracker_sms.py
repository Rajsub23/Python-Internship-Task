import requests
from bs4 import BeautifulSoup
from twilio.rest import Client
import time

# ================= USER CONFIGURATION =================

PRODUCT_URL = "https://www.amazon.in/dp/B09G9BL5CP"  # Product URL
TARGET_PRICE = 30000.00  # Target price

# Twilio credentials
ACCOUNT_SID = "your_account_sid"
AUTH_TOKEN = "your_auth_token"
TWILIO_NUMBER = "+1234567890"   # Twilio phone number
USER_NUMBER = "+919117879186"   # Your mobile number

CHECK_INTERVAL = 3600  # Check every 1 hour

# ======================================================


def get_price():
    headers = {
        "User-Agent":
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    response = requests.get(PRODUCT_URL, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    try:
        price = soup.find("span", class_="a-price-whole").text
        price = price.replace(",", "").strip()
        return float(price)
    except:
        print("❌ Unable to fetch price")
        return None


def send_sms(price):
    client = Client(ACCOUNT_SID, AUTH_TOKEN)

    message = f"""
    📉 PRICE DROP ALERT!

    Current Price: ₹{price}
    Target Price: ₹{TARGET_PRICE}

    Buy now:
    {PRODUCT_URL}
    """

    client.messages.create(
        body=message,
        from_=TWILIO_NUMBER,
        to=USER_NUMBER
    )

    print("📱 SMS alert sent successfully!")


def track_price():
    while True:
        print("🔍 Checking product price...")
        price = get_price()

        if price:
            print(f"💰 Current Price: ₹{price}")

            if price <= TARGET_PRICE:
                send_sms(price)
                break
        else:
            print("⚠️ Price not available")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    print("🛒 E-commerce Price Tracker (SMS Version) Started")
    track_price()

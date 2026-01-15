import requests
from bs4 import BeautifulSoup
import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ===================== USER CONFIGURATION =====================

PRODUCT_URL = "https://www.amazon.in/dp/B09G9BL5CP"  # Replace with your product URL
TARGET_PRICE = 30000.00  # Set your desired price

EMAIL_ADDRESS = "rajsubham928@gmail.com"      # Sender email
EMAIL_PASSWORD = "9117"        # Gmail App Password
RECEIVER_EMAIL = "rajsubham928@gmail.com"

CHECK_INTERVAL = 3600  # Time in seconds (1 hour)

# ===============================================================


def get_product_price():
    headers = {
        "User-Agent": 
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    response = requests.get(PRODUCT_URL, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")

    try:
        price = soup.find("span", class_="a-price-whole").get_text()
        price = price.replace(",", "").strip()
        return float(price)
    except:
        print("❌ Unable to fetch price")
        return None


def send_email(current_price):
    subject = "📉 Price Drop Alert!"
    body = f"""
    Good news!

    The price of your tracked product has dropped.

    Current Price: ₹{current_price}
    Target Price: ₹{TARGET_PRICE}

    Buy now: {PRODUCT_URL}
    """

    msg = MIMEMultipart()
    msg["From"] = EMAIL_ADDRESS
    msg["To"] = RECEIVER_EMAIL
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    with smtplib.SMTP("smtp.gmail.com", 587) as server:
        server.starttls()
        server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
        server.send_message(msg)

    print("📧 Email notification sent!")


def track_price():
    while True:
        print("🔍 Checking price...")
        price = get_product_price()

        if price:
            print(f"💰 Current Price: ₹{price}")

            if price <= TARGET_PRICE:
                send_email(price)
                break
        else:
            print("⚠️ Price not available")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    print("🛒 E-commerce Price Tracker Started")
    track_price()

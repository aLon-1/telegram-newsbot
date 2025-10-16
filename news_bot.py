import requests
from datetime import datetime
import schedule
import time

# === CONFIG ===
BOT_TOKEN = "7760911283:AAHVbJJDc834QiC9ug2RckQcl9aFb1nUpzs"  # your bot token
CHAT_ID = 6363072036  # your numeric chat ID

# === FUNCTIONS ===
def send_message(text):
    """Send a message to Telegram chat"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "disable_web_page_preview": True
    }
    try:
        requests.post(url, data=payload, timeout=10)
    except Exception as e:
        print(f"Failed to send message: {e}")

def fetch_rss(source_name, url):
    """Fetch top 3 headlines from RSS feed"""
    headlines = []
    try:
        r = requests.get(url, timeout=10)
        items = r.text.split("<item>")[1:4]  # top 3 items
        for item in items:
            try:
                title = item.split("<title>")[1].split("</title>")[0]
                link = item.split("<link>")[1].split("</link>")[0]
                headlines.append(f"• {source_name}: {title}\n{link}")
            except:
                continue
    except Exception as e:
        headlines.append(f"⚠️ {source_name}: could not fetch ({e})")
    return headlines

def get_news():
    """Fetch news from all sources"""
    rss_sources = {
        "Le Monde": "https://www.lemonde.fr/rss/une.xml",
        "Der Spiegel": "https://www.spiegel.de/international/index.rss",
        "Daily Telegraph": "https://www.telegraph.co.uk/rss.xml",
        "The Guardian": "https://www.theguardian.com/world/rss",
        "WSJ": "https://www.wsj.com/xml/rss/3_7085.xml",
        "NYT": "https://rss.nytimes.com/services/xml/rss/nyt/HomePage.xml",
        "Variety": "https://variety.com/feed/",
        "Rolling Stone": "https://www.rollingstone.com/feed/",
        "The Verge": "https://www.theverge.com/rss/index.xml",
        "Forbes": "https://www.forbes.com/news/feed/"
    }

    osint_sources = {
        "Bellingcat": "https://www.bellingcat.com/feed/",
        "ReliefWeb": "https://reliefweb.int/updates/rss"
    }

    all_headlines = []

    for name, url in rss_sources.items():
        all_headlines.extend(fetch_rss(name, url))
    for name, url in osint_sources.items():
        all_headlines.extend(fetch_rss(name, url))

    if not all_headlines:
        all_headlines.append("⚠️ No headlines found right now.")

    return "\n\n".join(all_headlines)

def send_news():
    """Send news update"""
    news = get_news()
    send_message(f"🗞 World News & OSINT Summary ({datetime.now().strftime('%H:%M')})\n\n{news}")

# === MAIN ===
if __name__ == "__main__":
    send_message("✅ Bot started and running.")

    # Schedule news at 06:00 and 18:00 daily
    schedule.every().day.at("06:00").do(send_news)
    schedule.every().day.at("18:00").do(send_news)

    # Keep the bot running
    while True:
        schedule.run_pending()
        time.sleep(60)



C:\Users\ALONM\AppData\Local\Programs\Python\Launcher\py.exe
C:\Users\ALONM\news_bot\news_bot.py
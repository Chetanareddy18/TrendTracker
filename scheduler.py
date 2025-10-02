import schedule
import time
import subprocess

def run_scraper():
    print("⏳ Running scraper...")
    subprocess.run(["python", "trendtracker_scrapper.py"])
    print("✅ Scraper finished.\n")

# Schedule every 10 minutes
schedule.every(10).minutes.do(run_scraper)

print("🔁 Auto-scheduler started! Scraper will run every 10 minutes.")
run_scraper()  # Initial run

while True:
    schedule.run_pending()
    time.sleep(1)

import schedule
import time
from main import run_pipeline

def job():
    print("Pipeline started...")

    try:
        run_pipeline()
        print("Pipeline finished successfully.")
    except Exception as e:
        print("Pipeline failed:", e)


#  Change time as needed
schedule.every().day.at("10:00").do(job)

print("Scheduler started... Waiting for scheduled time.")

while True:
    schedule.run_pending()
    time.sleep(5)
import asyncio
from apscheduler.schedulers.background import BackgroundScheduler
from app.database import SessionLocal
from app.models import Monitor
from app.monitor_logic import check_single_monitor

scheduler = BackgroundScheduler()

def run_monitor_checks():
    db = SessionLocal()
    monitors = db.query(Monitor).filter(Monitor.is_active == True).all()

    async def run_all():
        tasks = [check_single_monitor(db, monitor) for monitor in monitors]
        await asyncio.gather(*tasks)

    asyncio.run(run_all())
    db.close()

def start_scheduler():
    scheduler.add_job(run_monitor_checks, "interval", seconds=60)
    scheduler.start()
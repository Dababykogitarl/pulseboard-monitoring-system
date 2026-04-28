import httpx
import time
from datetime import datetime
from app.crud import create_check_result
from app.alerts import send_discord_alert

async def check_single_monitor(db, monitor):
    start_time = time.time()

    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            response = await client.get(
                monitor.url,
                timeout=10.0,
                headers={"User-Agent": "PulseBoard/1.0"}
            )

        response_time = round((time.time() - start_time) * 1000, 2)
        body_text = response.text

        status = "UP"
        error_message = None

        if response_time > 2000:
            status = "SLOW"

        if response.status_code >= 400:
            status = "DOWN"
            error_message = f"HTTP {response.status_code}"

        if monitor.expected_keyword and status != "DOWN":
            if monitor.expected_keyword.lower() not in body_text.lower():
                status = "DOWN"
                error_message = "Keyword not found"

        create_check_result(
            db=db,
            monitor_id=monitor.id,
            status=status,
            status_code=response.status_code,
            response_time=response_time,
            error_message=error_message
        )

        previous_status = monitor.status
        monitor.status = status
        monitor.last_checked = datetime.utcnow()
        db.commit()

        if previous_status == "DOWN" and status in ["UP", "SLOW"]:
            await send_discord_alert(f"Monitor RECOVERED: {monitor.name}")
        elif previous_status != "DOWN" and status == "DOWN":
            await send_discord_alert(f"Monitor DOWN: {monitor.name} - {error_message}")

    except Exception as e:
        create_check_result(
            db=db,
            monitor_id=monitor.id,
            status="DOWN",
            status_code=None,
            response_time=None,
            error_message=str(e)
        )

        previous_status = monitor.status
        monitor.status = "DOWN"
        monitor.last_checked = datetime.utcnow()
        db.commit()

        if previous_status != "DOWN":
            await send_discord_alert(f"Monitor DOWN: {monitor.name} - {str(e)}")
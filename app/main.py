from fastapi import FastAPI, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import Base, engine, SessionLocal
from app.crud import create_monitor, get_monitors, get_monitor, get_check_results, calculate_uptime, delete_monitor, pause_monitor, resume_monitor
from app.scheduler import start_scheduler

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PulseBoard")

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def startup_event():
    start_scheduler()

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    monitors = get_monitors(db)

    total = len(monitors)
    up = sum(1 for m in monitors if m.status == "UP")
    down = sum(1 for m in monitors if m.status == "DOWN")
    slow = sum(1 for m in monitors if m.status == "SLOW")

    monitor_data = []
    for m in monitors:
        uptime = calculate_uptime(db, m.id)
        monitor_data.append({
            "monitor": m,
            "uptime": uptime
        })

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "monitors": monitor_data,
            "total": total,
            "up": up,
            "down": down,
            "slow": slow
        }
    )

@app.post("/add-monitor")
def add_monitor(
    name: str = Form(...),
    url: str = Form(...),
    expected_keyword: str = Form(""),
    check_interval: int = Form(60),
    db: Session = Depends(get_db)
):
    keyword = expected_keyword if expected_keyword.strip() else None
    create_monitor(db, name, url, keyword, check_interval)
    return RedirectResponse(url="/", status_code=303)

@app.post("/delete-monitor/{monitor_id}")
def remove_monitor(monitor_id: int, db: Session = Depends(get_db)):
    delete_monitor(db, monitor_id)
    return RedirectResponse(url="/", status_code=303)

@app.post("/pause-monitor/{monitor_id}")
def stop_monitor(monitor_id: int, db: Session = Depends(get_db)):
    pause_monitor(db, monitor_id)
    return RedirectResponse(url="/", status_code=303)

@app.post("/resume-monitor/{monitor_id}")
def start_monitor(monitor_id: int, db: Session = Depends(get_db)):
    resume_monitor(db, monitor_id)
    return RedirectResponse(url="/", status_code=303)

@app.get("/monitor/{monitor_id}", response_class=HTMLResponse)
def monitor_detail(monitor_id: int, request: Request, db: Session = Depends(get_db)):
    monitor = get_monitor(db, monitor_id)
    checks = get_check_results(db, monitor_id)
    uptime = calculate_uptime(db, monitor_id)

    chart_labels = []
    chart_values = []

    for check in reversed(checks[:20]):
        chart_labels.append(check.checked_at.strftime("%H:%M:%S"))
        chart_values.append(check.response_time if check.response_time is not None else 0)

    return templates.TemplateResponse(
        request=request,
        name="monitor_detail.html",
        context={
            "monitor": monitor,
            "checks": checks,
            "uptime": uptime,
            "chart_labels": chart_labels,
            "chart_values": chart_values
        }
    )

@app.get("/status/{monitor_id}", response_class=HTMLResponse)
def public_status(monitor_id: int, request: Request, db: Session = Depends(get_db)):
    monitor = get_monitor(db, monitor_id)
    checks = get_check_results(db, monitor_id)[:20]
    uptime = calculate_uptime(db, monitor_id)

    return templates.TemplateResponse(
        request=request,
        name="public_status.html",
        context={
            "monitor": monitor,
            "checks": checks,
            "uptime": uptime
        }
    )


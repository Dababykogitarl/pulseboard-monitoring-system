from sqlalchemy.orm import Session
from app.models import Monitor, CheckResult

def create_monitor(db: Session, name: str, url: str, expected_keyword: str = None, check_interval: int = 60):
    monitor = Monitor(
        name=name,
        url=url,
        expected_keyword=expected_keyword,
        check_interval=check_interval
    )
    db.add(monitor)
    db.commit()
    db.refresh(monitor)
    return monitor

def get_monitors(db: Session):
    return db.query(Monitor).all()

def get_monitor(db: Session, monitor_id: int):
    return db.query(Monitor).filter(Monitor.id == monitor_id).first()

def create_check_result(db: Session, monitor_id: int, status: str, status_code=None, response_time=None, error_message=None):
    check = CheckResult(
        monitor_id=monitor_id,
        status=status,
        status_code=status_code,
        response_time=response_time,
        error_message=error_message
    )
    db.add(check)
    db.commit()
    db.refresh(check)
    return check

def get_check_results(db: Session, monitor_id: int):
    return db.query(CheckResult).filter(CheckResult.monitor_id == monitor_id).order_by(CheckResult.checked_at.desc()).all()

def calculate_uptime(db: Session, monitor_id: int):
    checks = db.query(CheckResult).filter(CheckResult.monitor_id == monitor_id).all()
    total = len(checks)

    if total == 0:
        return 0

    up_checks = sum(1 for check in checks if check.status in ["UP", "SLOW"])
    return round((up_checks / total) * 100, 2)

def delete_monitor(db: Session, monitor_id: int):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if monitor:
        db.delete(monitor)
        db.commit()

def pause_monitor(db: Session, monitor_id: int):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if monitor:
        monitor.is_active = False
        db.commit()

def resume_monitor(db: Session, monitor_id: int):
    monitor = db.query(Monitor).filter(Monitor.id == monitor_id).first()
    if monitor:
        monitor.is_active = True
        db.commit()
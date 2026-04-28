from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Monitor(Base):
    __tablename__ = "monitors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    url = Column(String, nullable=False)
    expected_keyword = Column(String, nullable=True)
    check_interval = Column(Integer, default=60)
    is_active = Column(Boolean, default=True)
    is_public = Column(Boolean, default=True)
    status = Column(String, default="UNKNOWN")
    last_checked = Column(DateTime, nullable=True)

    checks = relationship("CheckResult", back_populates="monitor", cascade="all, delete")

class CheckResult(Base):
    __tablename__ = "check_results"

    id = Column(Integer, primary_key=True, index=True)
    monitor_id = Column(Integer, ForeignKey("monitors.id"))
    status = Column(String, nullable=False)
    status_code = Column(Integer, nullable=True)
    response_time = Column(Float, nullable=True)
    error_message = Column(String, nullable=True)
    checked_at = Column(DateTime, default=datetime.utcnow)

    monitor = relationship("Monitor", back_populates="checks")
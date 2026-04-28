from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class MonitorCreate(BaseModel):
    name: str
    url: str
    expected_keyword: Optional[str] = None
    check_interval: int = 60

class MonitorResponse(BaseModel):
    id: int
    name: str
    url: str
    expected_keyword: Optional[str]
    check_interval: int
    is_active: bool
    is_public: bool
    status: str

    class Config:
        from_attributes = True

class CheckResultResponse(BaseModel):
    id: int
    monitor_id: int
    status: str
    status_code: Optional[int]
    response_time: Optional[float]
    error_message: Optional[str]
    checked_at: datetime

    class Config:
        from_attributes = True
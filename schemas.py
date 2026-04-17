from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime
from models import JobStatus

class JobResponse(BaseModel):
    id: str
    status: JobStatus
    result: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

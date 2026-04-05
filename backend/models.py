from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class RawEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_time: datetime
    user_id: str
    event_name: str
    category: str
    amount: Decimal

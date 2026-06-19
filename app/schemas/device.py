from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.models.device import DeviceStatus, DeviceType


class DeviceCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    device_type: DeviceType
    status: DeviceStatus = DeviceStatus.CONNECTED


class DeviceUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    device_type: DeviceType | None = None
    status: DeviceStatus | None = None


class DeviceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    name: str
    device_type: str
    status: str
    connected_at: datetime

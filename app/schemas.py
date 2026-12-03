from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field

class PatientCreate(BaseModel):
    full_name: str = Field(...,min_length=2, max_length=100, examples=["Meera Krishnan"])
    age: int = Field(...,gt=0, le=130, examples=[34])
    blood_group: str | None = Field(default=None, max_length=5, example=["A-"])
    city: str = Field(default="Kochi", max_length=50)


class PatientUpdate(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=100)
    age: int | None = Field(default=None, gt=0, le=130)
    blood_group: str | None = Field(default=None, max_length=5)
    city: str | None = Field(default=None, max_length=50)
    is_active: bool | None = None


class PatientResponse(BaseModel):
    id: int
    full_name: str
    age: int
    blood_group: str | None
    city: str
    is_acitve: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
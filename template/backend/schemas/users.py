from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel

from models import AppUser


class UserOut(BaseModel):
    id: UUID
    email: str
    full_name: str
    role: str
    is_active: bool
    created_at: datetime | None = None
    status: str

    model_config = {"from_attributes": True}

    @classmethod
    def from_orm_with_status(cls, user: AppUser, status: str) -> "UserOut":
        return cls.model_validate(
            {
                "id": user.id,
                "email": user.email,
                "full_name": user.full_name,
                "role": user.role.value if hasattr(user.role, "value") else user.role,
                "is_active": user.is_active,
                "created_at": user.created_at,
                "status": status,
            }
        )


class RoleChangeRequest(BaseModel):
    role: Literal["admin", "viewer"]

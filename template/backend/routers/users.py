from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from models import AppUser, UserRole
from schemas.users import RoleChangeRequest, UserOut
from services.auth_service import require_admin

router = APIRouter(prefix="/api/users", tags=["users"])


@router.get("/", response_model=list[UserOut])
def list_users(
    _admin: Annotated[AppUser, Depends(require_admin)],
    db: Session = Depends(get_db),
):
    users = db.query(AppUser).filter(AppUser.is_removed.is_(False)).all()
    return [
        UserOut.from_orm_with_status(u, "active" if u.is_active else "inactive")
        for u in users
    ]


@router.patch("/{user_id}/role", response_model=UserOut)
def change_user_role(
    user_id: UUID,
    req: RoleChangeRequest,
    admin: Annotated[AppUser, Depends(require_admin)],
    db: Session = Depends(get_db),
) -> UserOut:
    if admin.id == user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Cannot change your own role",
        )
    user = db.query(AppUser).filter(AppUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.role = UserRole(req.role)
    db.commit()
    db.refresh(user)

    return UserOut.from_orm_with_status(user, "active" if user.is_active else "inactive")


@router.delete("/{user_id}", status_code=status.HTTP_200_OK)
def deactivate_user(
    user_id: UUID,
    admin: Annotated[AppUser, Depends(require_admin)],
    db: Session = Depends(get_db),
):
    if admin.id == user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot deactivate yourself")

    user = db.query(AppUser).filter(AppUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.is_active = False
    db.commit()
    return {"detail": "User deactivated"}


@router.patch("/{user_id}/reactivate", response_model=UserOut)
def reactivate_user(
    user_id: UUID,
    admin: Annotated[AppUser, Depends(require_admin)],
    db: Session = Depends(get_db),
) -> UserOut:
    user = db.query(AppUser).filter(AppUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    user.is_active = True
    db.commit()
    db.refresh(user)
    return UserOut.from_orm_with_status(user, "active")


@router.post("/{user_id}/remove", status_code=status.HTTP_200_OK)
def remove_user(
    user_id: UUID,
    admin: Annotated[AppUser, Depends(require_admin)],
    db: Session = Depends(get_db),
) -> dict:
    user = db.query(AppUser).filter(AppUser.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user.is_active is True:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User must be deactivated before removal",
        )
    user.is_removed = True
    db.commit()
    return {"detail": "User removed"}

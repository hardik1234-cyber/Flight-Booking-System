from crud.database import get_session
from crud.users import create_user, get_user_by_email
from fastapi import APIRouter, Depends, HTTPException, status
from schemas.users import UserCreate, UserRead
from sqlmodel import Session
from utils.email import send_email_async

router = APIRouter()


@router.post("/register", response_model=UserRead)
async def register(
    user_in: UserCreate,
    session: Session = Depends(get_session),  # noqa: B008
):
    user = get_user_by_email(session=session, email=user_in.email)

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered"
        )
    user = create_user(session=session, email=user_in.email, password=user_in.password)

    await send_email_async(
        subject="Welcome to the Flight Booking System",
        recipient=user_in.email,
        body=f"Hello {user_in.email},\n\nThanks you for registering",
    )

    return user

from crud.database import get_session
from crud.users import create_user, get_user_by_email
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from schemas.users import UserCreate, UserRead
from sqlmodel import Session
from utils.email import send_email_async

router = APIRouter()


@router.post("/register", response_model=UserRead)
async def register(
    background_tasks: BackgroundTasks,
    user_in: UserCreate,
    session: Session = Depends(get_session),  # noqa: B008
):
    user = get_user_by_email(session=session, email=user_in.email)

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered"
        )
    user = create_user(session=session, email=user_in.email, password=user_in.password)

    subject = "Welcome To Pushpak Aero Ventures"
    recipients = [user_in.email]
    body_text = f"Hello {user_in.email}, thank you for registering with us. We are excited to have you onboard"
    background_tasks.add_task(send_email_async, subject, recipients, body_text)

    return user

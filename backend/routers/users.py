from typing import Annotated

from crud.database import get_session
from crud.users import authenticate_user, create_user, get_user_by_email
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from models.auth import Token
from schemas.users import UserCreate, UserRead
from sqlmodel import Session
from utils.email import send_email_async
from utils.security import create_access_token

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
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already rev  gistered",
        )
    user = create_user(session=session, email=user_in.email, password=user_in.password)

    subject = "Welcome To Pushpak Aero Ventures"
    recipients = [user_in.email]
    body_text = f"Hello {user_in.email}, thank you for registering with us. We are excited to have you onboard"
    background_tasks.add_task(send_email_async, subject, recipients, body_text)

    return user


@router.post("/token", response_model=Token)
async def login(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    session: Annotated[Session, Depends(get_session)],
) -> Token:
    user = authenticate_user(session, form_data.username, form_data.password)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.email})

    return Token(
        access_token=access_token,
        token_type="bearer",
    )

from fastapi import Depends, HTTPException, APIRouter
from sqlmodel import select
from typing import Annotated
from app.dependencies import SessionDep, get_current_user
from app.schemas.user_schemas import CreateUser, Token
from app.models.user_model import User
from app.auth import hash_password, verify_password, create_access_token
from fastapi.security import OAuth2PasswordRequestForm

 
# ------------------ REGISTER ------------------
router = APIRouter()

@router.post("/register")
def register(user_data: CreateUser, session: SessionDep):

    existing_user = session.exec(
        select(User).where(User.email == user_data.email)
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pwd = hash_password(user_data.password)

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_pwd,
    )

    session.add(new_user)
    session.commit()
    session.refresh(new_user)

    return new_user


# ------------------ LOGIN ------------------

@router.post("/login", response_model=Token)
def login(
    session: SessionDep,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
):

    user = session.exec(
        select(User).where(User.email == form_data.username)
    ).first()

    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token({"sub": user.email})

    return {"access_token": token, "token_type": "bearer"}


# ------------------ PROFILE ------------------

@router.get("/profile")
def profile(current_user: Annotated[User, Depends(get_current_user)]):

    return {
        "name": current_user.name,
        "email": current_user.email,
    }

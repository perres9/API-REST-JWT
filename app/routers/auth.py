"""
Authentication Routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserResponse
from app.schemas.token import Token
from app.services.user import UserService
from app.services.auth import AuthService, get_current_user
from app.models.user import User

router = APIRouter()


@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Registrar um novo usuário.
    
    - **email**: Email válido e único
    - **username**: Nome de usuário único (3-100 caracteres)
    - **password**: Senha (mínimo 8 caracteres)
    - **full_name**: Nome completo (opcional)
    """
    user_service = UserService(db)
    
    # Check if email already exists
    if user_service.exists_email(user_data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado",
        )
    
    # Check if username already exists
    if user_service.exists_username(user_data.username):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Nome de usuário já existe",
        )
    
    user = user_service.create(user_data)
    return user


@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """
    Fazer login e receber tokens JWT.
    
    - **username**: Email do usuário
    - **password**: Senha do usuário
    
    Retorna access_token e refresh_token.
    """
    auth_service = AuthService(db)
    user = auth_service.authenticate(email=form_data.username, password=form_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Usuário inativo",
        )
    
    tokens = auth_service.create_tokens(user)
    return tokens


@router.post("/refresh", response_model=Token)
async def refresh_token(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Renovar tokens JWT.
    
    Requer autenticação com token válido.
    Retorna novos access_token e refresh_token.
    """
    auth_service = AuthService(db)
    tokens = auth_service.create_tokens(current_user)
    return tokens


@router.get("/me", response_model=UserResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    """
    Obter dados do usuário autenticado.
    
    Requer autenticação com token válido.
    """
    return current_user

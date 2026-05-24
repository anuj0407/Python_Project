from fastapi import APIRouter, HTTPException, Depends,status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from Schemas.users import UserCreate
from auth import SECRET_KEY, ALGORITHM, create_access_token
from Schemas.users import UserResponse, get_user_from_json, UserInJson
from database import user_load_data, user_save_data
from auth import hash_password, verify_password, create_access_token
import jwt

router = APIRouter()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token: str = Depends(oauth2_scheme)) -> UserInJson:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except jwt.PyJWTError:
        raise credentials_exception
        
    user = get_user_from_json(username)
    if user is None:
        raise credentials_exception
        
    return user

@router.post("/register",response_model=UserResponse)
def register(user_data: UserCreate):
    db = user_load_data()
    
    if user_data.username in db:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed = hash_password(user_data.password)

    db[user_data.username] = {
        "username": user_data.username,
        "email": user_data.email,
        "hashed_password": hashed
    }
    user_save_data(db)
    return {"username":user_data.username,"email": user_data.email}

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = get_user_from_json(form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    if not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/users/me", response_model=UserResponse)
def read_users_me(current_user: UserInJson = Depends(get_current_user)):
    return current_user
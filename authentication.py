from typing import Annotated
from fastapi import Depends, FastAPI,HTTPException,Form,status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
import pydantic_model
from datetime import datetime,timedelta
from jose import JWTError, jwt
import db_models
from database import get_db

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="zzzz")

#def get_user(db:Session,user:pydantic_model.UserInDB):
    
    #user_info = db_models.verify(**user.model_dump())
    #db.add(user_info)
    #db.commit()
    #return user_info

def get_user(db:Session,user:pydantic_model.UserInDB):
    username = db_models.verify(**user.username.model_dump())
    if username:
        return username

def fake_decode(token):
    return get_user(db = Depends(get_db),user=token)


async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    user = fake_decode(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

async def check_disabeld(user:Annotated[pydantic_model.UserInDB,Depends(get_current_user)]):

    if user.disabled == True:
        raise HTTPException(status_code=True,detail="Inactive user")
    return user
    

@app.post("/token")
async def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user_dict = fake_users_db.get(form_data.username)
    if not user_dict:
        raise HTTPException(status_code=400, detail="Incorrect username or password")

@app.post("/user",response_model = pydantic_model.UserInDB)
def create_user(db:Annotated[Session,Depends(get_db)],user:Annotated[pydantic_model.UserInDB,Form(...)]):
    return get_user(db=db,user=user)






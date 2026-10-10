from pydantic import BaseModel
from typing import Optional
from typing import Annotated
from fastapi import Depends,FastAPI
from fastapi.security import OAuth2PasswordBearer

app = FastAPI()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

class InputFeatures(BaseModel):

    id : int
    area : float 
    num_bedrooms:int

class InputFeaturesUpdate(BaseModel):
    area: Optional[float] = None
    num_bedrooms: Optional[int] = None
    price: Optional[float] = None


class prediction(InputFeatures):

    price:float = 1000

class Config:
    
    from_attributes = True 

## Authentication steps

### create pydantic model for user authentication

class user(BaseModel):
    
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None

class UserInDB(user):
    hashed_password: str



    







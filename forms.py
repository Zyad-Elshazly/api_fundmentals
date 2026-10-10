from fastapi import FastAPI,Form,HTTPException,File,UploadFile
from typing import Annotated
from pydantic import BaseModel
import re

app = FastAPI()

class form_data(BaseModel):
    user_name: str
    password: str = "#235@"

@app.post("/login")
def login(user_data:Annotated[form_data, Form(...)]):

    
    return {"msg":"login successfully"} 

@app.post("/upload_files")
def upload(UploadedFile:UploadFile = File()):
    return {"file":UploadedFile.filename}

    
    


from fastapi import FastAPI,Depends,Form,HTTPException
from typing import Annotated
from sqlalchemy.orm import Session
import crud
from database import get_db
import pydantic_model

app = FastAPI()

@app.post("/points",response_model=pydantic_model.prediction,status_code = 201)
def save(inputs:Annotated[pydantic_model.InputFeatures, Form(...)],db:Session = Depends(get_db)):

    return crud.create_(db=db,pred=inputs)

print("******************* Creation Done *************************")

@app.get("/preds")
def get(db:Session = Depends(get_db)):
    return crud.retrive(db=db)

print("**********retrieving***********************")

@app.get("/specific_retrive/{id}")
def get_sp(id:int,db:Annotated[Session, Depends(get_db)]):
    
    sp_id = crud.specific_retrive(id=id,db=db)
    if sp_id:

        return sp_id
    
    else:
        
        raise HTTPException(status_code=500,detail="Internel Server Error!,check crud file or database")
    
print("********************** Retrieving Done *************************")

@app.put("/update/{id}",response_model=pydantic_model.prediction)
def update(id:int,db:Annotated[Session,Depends(get_db)],data:pydantic_model.InputFeaturesUpdate):

    return crud.update(id=id,db=db,data=data)

print("************************ Update all Done ***************************")


@app.patch("/update_o/{id}",response_model=pydantic_model.prediction)
def update_partially(id:int,db:Annotated[Session,Depends(get_db)],data:pydantic_model.InputFeaturesUpdate):

    return crud.update_partialy(id=id,db=db,data=data)

print("*************** Update Partially Done ************************")

@app.delete("/delete/{id}")
def delete(id:int,db:Annotated[Session,Depends(get_db)]):
    
    return crud.delete(id=id,db=db)

print("********************** Delete Done *************************")






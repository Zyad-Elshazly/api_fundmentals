from pydantic_model import prediction
from fastapi import FastAPI,Form,Depends,HTTPException
from typing import Annotated
from database import LocalSession,engine,get_db
import db_models
from sqlalchemy.orm import Session
from sqlalchemy import select
import pydantic_model

db_models.base.metadata.create_all(bind=engine)


print("****************** the connection is done ******************************")





data_points = [prediction(id=4,area=500,num_bedrooms=5,price = 100000),
               prediction(id=5,area=450,num_bedrooms=4,price = 6000000),
               prediction(id=6,area=250,num_bedrooms=6,price=55000000)
               ]

data_points_2 = [prediction(id=1,area=240,num_bedrooms=5,price = 5000000),
               prediction(id=2,area=300,num_bedrooms=4,price = 2200000),
               prediction(id=3,area=350,num_bedrooms=3,price=44000000)
               ]


#def init_db():
    #db = LocalSession()
    #count = db.query(db_models.inputs).count
    #if count == 0:
    
        #for obs in data_points:
            #db.add(db_models.inputs(**obs.model_dump()))

        #db.commit()
    #print("this query is repeated")
#init_db()




def create(db:Session,obs):

    for ob in obs:
        
        result = db_models.inputs(**ob.model_dump())
        db.add(result)
    db.commit()
#create(db = LocalSession(),obs=data_points_2)


def create_(db:Session,pred:pydantic_model.InputFeatures):
    result_ = db_models.inputs(**pred.model_dump())
    db.add(result_)
    db.commit()
    return result_


def retrive(db:Session):
    pred = db.query(db_models.inputs).all()
    return pred

#### retrieve specific id
def specific_retrive(id:int,db:Session):
    data = db.execute(select(db_models.inputs).where(db_models.inputs.id == id ))
    rows = data.scalars().first()
    return rows


print("***************** created Done***************")

def update(id:int,db:Session,data:pydantic_model.InputFeaturesUpdate):
    resource = db.execute(select(db_models.inputs).where(db_models.inputs.id == id))
    json_resource = resource.scalars().first()
    json_resource.area = data.area
    json_resource.num_bedrooms = data.num_bedrooms
    json_resource.price = data.price
    db.commit()
    return json_resource
    
print("************************* Update Done ********************")


def update_partialy(id:int,db:Session,data:pydantic_model.InputFeaturesUpdate):

    resource = db.execute(select(db_models.inputs).where(db_models.inputs.id == id))
    resource_json = resource.scalars().first()
    resource_json.num_bedrooms = data.num_bedrooms
    db.commit()
    return resource_json

print("******************** Updated partially Done **************************")

def delete(id:int,db:Session):
    resource = db.execute(select(db_models.inputs).where(db_models.inputs.id == id))
    resource_json = resource.scalars().first()
    db.delete(resource_json)
    db.commit()

print("******************* Delete Done ************************")


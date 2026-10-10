from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer,Float,String,Boolean,VARCHAR

base = declarative_base()

class inputs(base):

    __tablename__ = "Houses Data"


    id = Column(Integer,primary_key = True)
    area = Column(Float,nullable=False)
    num_bedrooms = Column(Integer,nullable=False)
    #SwimmingPool = Column(Boolean)
    #view = Column(VARCHAR(500))
    price = Column(Float,nullable=True)

class verify(base):

    __tablename__ = "author"

    user_id = Column(Integer,primary_key=True)

    username = Column(VARCHAR(100),primary_key=False)
    hashed_password = Column(VARCHAR(50),primary_key=False,nullable=False)
    email = Column(VARCHAR(100),nullable=False)
    full_name = Column(VARCHAR(150),nullable=True)
    disabled = Column(Boolean,nullable=True)




from fastapi import FastAPI,HTTPException
import mysql.connector
from mysql.connector import Error


app = FastAPI()



def db_connect():

    connection = mysql.connector.connect(host="localhost",user="root",password="25JANb@ck",database="college")
    return connection

@app.get("/colleg_info")
def get_info(gpa:float):
    try:
        conn = db_connect()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM instructors")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows
    except Error as e:
        raise HTTPException(status_code=500,detail=str(e))
    
## Adding new resources to data


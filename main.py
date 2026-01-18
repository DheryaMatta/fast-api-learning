from fastapi import FastAPI,HTTPException,Path,Query
from pydantic import BaseModel,Field
from fastapi.responses import JSONResponse
from typing import Dict
import json

class Patient(BaseModel):
    patient_id:str
    name:str
    age:int
    gender:str
    blood_group:str
    contact:Dict[str,str]



app=FastAPI()
def load_data():
    with open("text.json","r") as f:
        data=json.load(f)
    return data

def save_data(data):
    with open("text.json","w") as f:
        json.dump(data,f)



@app.get("/")
def home():
    return{ "message": "hello"}

@app.get("/about")
def about():
    return{"message":"this is first fastapi project"}

@app.get("/view")
def view():
    data=load_data()

    return data 

@app.get("/patient/{patient_id}")    #path paramete
def patient(patient_id:str=Path(...,description="give the id of the patient",example="P001")):    #path function
    data = load_data()
    
    for patient in data["patients"]:
        if patient["patient_id"] == patient_id:
            return patient

    raise HTTPException(status_code=404,detail="patient not found")   #HTTPException

@app.get('/sort')  #query parametr and function
def sort(sort_by:str=Query(...,description="sort on basis of height,weight"),order:str=Query('asc',description='sort in asc or desc order')):
    valid_fields=['height','weight']

    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"invalid field select from {valid_fields}")
    
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail="invalid choice select from asc or desc")

    #code for data whic needs to sorted  

@app.post('/create')
def patient_create(patient:Patient):

    data=load_data()
    for i in data["patients"]:
        if patient.patient_id==i["patient_id"]:
            raise HTTPException(status_code=400,detail="id already exists")
        
    data["patients"].append(patient.model_dump(exclude="patient_id"))


    save_data(data)

    return JSONResponse(status_code=201,content={"message":"patient created"})


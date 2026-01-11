from fastapi import FastAPI,HTTPException
import json

app=FastAPI()
def load_data():
    with open("text.json","r") as f:
        data=json.load(f)
    return data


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

@app.get("/patient/{patient_id}")
def patient(patient_id:str):
    data = load_data()
    
    for patient in data["patients"]:
        if patient["patient_id"] == patient_id:
            return patient

    raise HTTPException(status_code=404,detail="patient not found")
from fastapi import FastAPI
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
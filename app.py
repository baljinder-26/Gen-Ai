# uvicorn pip install uvicorn
import uvicorn
import pandas as pd
import joblib
import numpy as np
from fastapi import FastAPI

# api can be get post update delete
# uvicorn filename:object name --reload
# uvicorn app:app --reload
app=FastAPI()
# without variable 
@app.get('/')
def index():
    return {'message':'Welcome to nakodar'}
@app.get('/@')
def dekho():
    return {'name':'baljinder'}
@app.get('/{coding}')
def see(coding:str):
    return {'you are  specialised in':f"{coding}"}
if __name__=='__main__':
    uvicorn.run(app,host='127.0.0.1',port =9000)

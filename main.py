from fastapi import FastAPI,Depends
from pydantic import BaseModel
from sqlalchemy import create_engine,session 
from sqlalchemy.orm import sessionmaker,declarative_class
from models import Base,engine,user,sessionLocal
DBI_URI=""

app = FastAPI()
@app.on_event("start_up")
    def users(db.se)
@app.get("/")
def home():
    return {"message": "home"}
class Item(BaseModel):
    name: str
    age: int
    present: bool = True  # default True

@app.post("/data")
def post_data(item: Item):
    return item

@app.get("/data/{id}")
def get_user_sync(id: int):
    return {"id": id, "mode": "sync"}

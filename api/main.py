from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models as models
from schemas import ItemCreate


Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --------------------------- endpoints ----------------------------------

@app.get("/items/")
def read_items(db:Session = Depends(get_db)):
    return db.query(models.Item).all()



@app.post("/items/")
def create_item(body:ItemCreate, db:Session = Depends(get_db)):
    title = body.title
    description = body.description
    isCompleted = body.isCompleted 
    item = models.Item(title=title, description=description, completed = isCompleted)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


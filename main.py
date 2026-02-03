from fastapi import FastAPI, status, HTTPException, Depends
from sqlalchemy.orm import Session
from database import Base, engine, get_db
from models import Users
from schemas import UserCreate

app = FastAPI()
Base.metadata.create_all(bind=engine)


# API endpoints
@app.post('/auth/register', status_code=status.HTTP_201_CREATED)
def user_registration(payload: UserCreate, db: Session = Depends(get_db)):
    try:
        user = Users(name=payload.name, email=payload.email, password=payload.password)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    except Exception as e:
        return e
from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import date

DATABASE_URL = "postgresql://admin604:Jass604+@localhost:5432/association_db"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

origins = [
    "http://localhost:3000",  # React
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# MODELE MEMBRE
class Membre(Base):
    __tablename__ = "membres"
    id = Column(Integer, primary_key=True)
    nom = Column(String)
    email = Column(String)
    filiere = Column(String)
    date_inscription = Column(Date)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "API Association Etudiante"}
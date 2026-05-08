from fastapi import FastAPI
from app.db import engine, Base
from app import models 
from app.routes.auth_routes import router as auth_router
from app.routes.health_routes import router as health_router
from app.routes.ml_routes import router as ml_router
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
app.include_router(auth_router)
app.include_router(health_router)
app.include_router(ml_router)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def root():
    return {"message": "kodaka"}
@app.get("/kodaka")
def root1():
    return {"message": "kodaka2"}
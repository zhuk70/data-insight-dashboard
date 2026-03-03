from fastapi import FastAPI
from app.routes import dataset_routes

app = FastAPI()

app.include_router(dataset_routes.router)

@app.get("/")
def read_root():
    return {"message": "API funcionando perfeitamente"}
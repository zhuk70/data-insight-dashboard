from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.dataset import Dataset
from app.schemas.dataset_schema import DatasetCreate
import shutil
import os
import pandas as pd

router = APIRouter(prefix="/datasets", tags=["Datasets"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_dataset(dataset: DatasetCreate, db: Session = Depends(get_db)):
    new_dataset = Dataset(
        name=dataset.name,
        file_path=dataset.file_path
    )
    db.add(new_dataset)
    db.commit()
    db.refresh(new_dataset)
    return new_dataset

@router.get("/")
def list_datasets(db: Session = Depends(get_db)):
    return db.query(Dataset).all()

@router.post("/upload")
def upload_dataset(
    name: str,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    upload_folder = "uploads"
    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    new_dataset = Dataset(
        name=name,
        file_path=file_path
    )

    db.add(new_dataset)
    db.commit()
    db.refresh(new_dataset)

    return new_dataset

@router.get("/{dataset_id}/analyze")
def analyze_dataset(dataset_id: int, db: Session = Depends(get_db)):

    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()

    if not dataset:
        return {"error": "Dataset não encontrado"}

    try:
        df = pd.read_csv(dataset.file_path)

        analysis = {
            "columns": list(df.columns),
            "rows": len(df),
            "summary": df.describe(include="all").fillna("").to_dict()
        }

        return analysis

    except Exception as e:
        return {"error": str(e)}
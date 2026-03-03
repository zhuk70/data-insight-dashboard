from app.database import engine, Base
from app.models.dataset import Dataset

Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")


from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fc4221dda30f4415be354e3b513c313e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzAyMDU3ODUsInAiOnsicm9hIjp7Im5zIjpbIjg5YzAwZTI0LTY1ZDYtNGM5My05ODlmLTMyODhmYTdlOGZkYyJdfSwicnciOnsibnMiOlsiODljMDBlMjQtNjVkNi00YzkzLTk4OWYtMzI4OGZhN2U4ZmRjIl19fSwicmlkIjoiZmNiNTVmYWItZmI1Zi00MmExLWE5M2MtOTVkNzExN2YzOTQ3In0.BmXC38iwo7WNKaIz4qvTYtqdrOlM2hAD2BFdtOleg-jBR_vqXJF0rVY07mbC-eAr_gaNeygh5Y71UpdaYDctCw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


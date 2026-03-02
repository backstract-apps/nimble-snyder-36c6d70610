

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ccc1a76bf59c4e729be9b2c9096ed479-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzI0NDExOTgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNhZGJhLTQyMDEtNzYxOC1hZDE2LTA3ZGQ4YThhNWI5NyJdfSwicnciOnsibnMiOlsiMDE5Y2FkYmEtNDIwMS03NjE4LWFkMTYtMDdkZDhhOGE1Yjk3Il19fSwicmlkIjoiYzQyYmJiMGEtMDY5ZC00YWNlLThiMzYtM2Q2NzAxMTgyYmM5In0.HdbXrY2LTf6brfBcG2IFhiGsujW6zWpmaemKX-aoOxOT5TH99mEda-XgK8t8fdj6XGkzEF1c1f1saw0H3tfICA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


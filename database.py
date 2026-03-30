

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-db9ed46046e64c46ba2f4246a536e030-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQyNzA0MjEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQxYWMxLWZjMDEtN2MzMS1hNzkwLTcwMjBmY2U0NTRiMCJdfSwicnciOnsibnMiOlsiMDE5ZDFhYzEtZmMwMS03YzMxLWE3OTAtNzAyMGZjZTQ1NGIwIl19fSwicmlkIjoiZWFlOTI5N2ItMGUzNC00ZTM1LWE0NzUtYjM5OGJlYTk3ZWZmIn0.CEBCMiKmDznWhYBUzoUIwRkeZEK8roxUkoBMSIMjP69GuVFu5Mk-diZaH3P1TxnZVuJ_5_gz2CB3jGTPdiKlAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()




from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-59349623f28747e4aaf72f8267bc99f7-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzgxNDMzMDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUwMTk5LThlMDEtN2QyMC1hMzU5LTJmZjlmNGE2MmRjNyJdfSwicnciOnsibnMiOlsiMDE5ZTAxOTktOGUwMS03ZDIwLWEzNTktMmZmOWY0YTYyZGM3Il19fSwicmlkIjoiOTNlNTM3NTQtMDFjMS00NjJmLTkzZmItM2VlMmI1N2M0NjBlIn0.q5Yzd5ESHseTtrttu0yvuUDBoRjxYpyPWd0FdHWN7hvRAi5oh3DNs93vHhW0ruJoeNLHnv0ehtv5Gr_ehGLZCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()


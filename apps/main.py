from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from .database import Base, engine
from .routers import users, resume, job
from . import models

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Resume Analyzer")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(users.router)
app.include_router(resume.router)
app.include_router(job.router)

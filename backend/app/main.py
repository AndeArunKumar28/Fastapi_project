from fastapi import FastAPI
from app.database.database import Base, engine
from app.routers import post_routers, user_routers

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(post_routers.router)
app.include_router(user_routers.router)

@app.get("/health")
def home():
   return {"Health_Status": "OK"}
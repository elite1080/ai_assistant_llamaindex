from fastapi import FastAPI
from app.routes.chat import router as chat_router
from app.routes.recommend import router as recommend_router
app = FastAPI()

app.include_router(chat_router)
app.include_router(recommend_router)

@app.get("/")
def root():
    return {"message": "AI Product Assistant Backend Running"}
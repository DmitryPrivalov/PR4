# api.py
from fastapi import FastAPI
from todo import todo_router  # Импортируем роутер

app = FastAPI()

@app.get("/")
async def welcome() -> dict:
    return {"message": "Добро пожаловать в мой планировщик задач!"}

# Подключаем роутер к главному приложению
app.include_router(todo_router)
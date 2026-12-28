import os
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints

# Uygulamanın çalıştığı ortam; APP_ENV verilmezse "development" kullanılır
APP_ENV = os.environ.get("APP_ENV", "development")

app = FastAPI(title="Görev Yönetim API")


# Kullanıcının yeni görev eklerken göndereceği veri
class TaskCreate(BaseModel):
    # Baştaki ve sondaki boşluklar silinir, ardından uzunluk kontrol edilir
    title: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=200),
    ]


# API'nin sakladığı ve döndürdüğü görev
class Task(BaseModel):
    id: int
    title: str


# Görevler bellekte tutulur; uygulama yeniden başlayınca sıfırlanır
tasks: list[Task] = []
next_id = 1

# Belleğin dolmasını önlemek için saklanabilecek en fazla görev sayısı
MAX_TASKS = 1000


@app.get("/")
async def root():
    return {"message": "Görev Yönetim API'si çalışıyor"}


@app.get("/health")
async def health():
    return {"status": "ok", "environment": APP_ENV}


@app.get("/tasks")
async def list_tasks() -> list[Task]:
    return tasks


@app.post(
    "/tasks",
    status_code=201,
    responses={409: {"description": "Görev sınırına ulaşıldı"}},
)
async def create_task(new_task: TaskCreate) -> Task:
    global next_id
    if len(tasks) >= MAX_TASKS:
        raise HTTPException(
            status_code=409,
            detail=f"En fazla {MAX_TASKS} görev eklenebilir",
        )
    task = Task(id=next_id, title=new_task.title)
    tasks.append(task)
    next_id += 1
    return task


@app.delete(
    "/tasks/{task_id}",
    responses={404: {"description": "Görev bulunamadı"}},
)
async def delete_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)
            return {"message": "Görev silindi"}
    raise HTTPException(status_code=404, detail="Görev bulunamadı")

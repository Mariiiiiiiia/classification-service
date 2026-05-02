from fastapi import FastAPI, HTTPException
from celery.result import AsyncResult
from pydantic import BaseModel
from src.tasks import start_task, celery_app
from src.logger_config import logger
import uuid

app = FastAPI()


class PredictRequest(BaseModel):
    text: str


@app.post("/predict")
async def predict(request: PredictRequest):
    request_id = str(uuid.uuid4())[:8]
    with logger.contextualize(request_id=request_id, task_id='none', module="api"):
        logger.info(f"Запрос /predict")
        if not request.text or not request.text.strip():
            raise HTTPException(status_code=400, detail="Text cannot be empty")

        task = start_task.delay(request.text.strip(), request_id)
        return {"task_id": task.id, "status": "pending"}


@app.get("/status/{task_id}")
async def get_status(task_id: str):
    request_id = str(uuid.uuid4())[:8]
    with logger.contextualize(request_id=request_id, task_id=task_id, module="api"):
        logger.info(f"Запрос /status")
        try:
            task = AsyncResult(task_id, app=start_task)

            # Проверяем, существует ли задача (есть ли результат в бэкенде)
            if task.status == "PENDING":
                key = celery_app.backend.get_key_for_task(task_id)
                if not celery_app.backend.client.exists(key):
                    return {"task_id": task_id, "status": "not_found"}

            status_map = {
                "PENDING": "pending",
                "STARTED": "processing",
                "SUCCESS": "completed",
                "FAILURE": "failed"
            }
            return {"task_id": task_id, "status": status_map.get(task.status, "unknown")}

        except Exception:
            return {"task_id": task_id, "status": "not_found"}


@app.get("/result/{task_id}")
async def get_result(task_id: str):
    request_id = str(uuid.uuid4())[:8]
    with logger.contextualize(request_id=request_id, task_id=task_id, module="api"):
        logger.info(f"Запрос /result")

        try:
            task = AsyncResult(task_id, app=start_task)

            if task.status == "PENDING":
                key = celery_app.backend.get_key_for_task(task_id)
                if not celery_app.backend.client.exists(key):
                    return {"task_id": task_id, "status": "not_found"}

            if task.status == "SUCCESS":
                return task.result
            elif task.status in ("PENDING", "STARTED"):
                return {"status": "not_ready", "message": "Result not ready yet"}
            else:
                return {"status": "failed", "message": "Task execution failed"}

        except Exception:
            return {"status": "failed", "message": "Task execution failed"}
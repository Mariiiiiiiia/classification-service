from celery import Celery
from src.model_loader import model_service
from src.logger_config import logger
from src.settings import settings

# Подключение к Redis
celery_app = Celery(
    "review_tasks",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL
)

# Настройки Celery
celery_app.conf.update(
    task_track_started=True,
    task_time_limit=30,
    task_soft_time_limit=25,
)


@celery_app.task(bind=True)
def start_task(self, text: str, request_id: str):
    """Задача на классификацию отзыва"""
    task_id = self.request.id

    with logger.contextualize(task_id=task_id, request_id=request_id, module="celery"):
        logger.info(f"Задача начата. Текст: {text[:50]}...")
        try:
            result = model_service.predict(text)
            logger.info(f"Задача выполнена. Результат: {result}")
            return result
        except Exception as e:
            logger.error(f"Ошибка: {str(e)}")
            return {"status": "error"}
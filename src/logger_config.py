import sys
from loguru import logger
from src.settings import settings


def setup_logging():
    logger.remove()

    # Формат: время | уровень | module | request_id | task_id | сообщение
    log_format = (
        "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level}</level> | "
        "{extra[module]} | "
        "req={extra[request_id]} | "
        "task={extra[task_id]} | "
        "<level>{message}</level>"
    )

    logger.add(
        sys.stderr,
        format=log_format,
        level=settings.LOG_LEVEL,
        enqueue=True,
    )

    # Файл
    logger.add(
        "logs/service.log",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level} | req={extra[request_id]} | task={extra[task_id]} | module = {extra[module]}| {message}",
        level=settings.LOG_LEVEL,
        rotation="100 MB",
        enqueue=True,
    )

    return logger


logger = setup_logging()
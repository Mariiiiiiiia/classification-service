# Review Classification Service

Сервис для классификации отзывов ресторанов на русском языке.

Используется модель **ruBert-base**, дообученная с использованием **LoRA** 

## Результаты экспериментов

### Сводная таблица

| Модель | Режим | Test Accuracy | Лучшая эпоха | Val Acc (max) | Val Loss (min) |
|--------|-------|---------------|--------------|---------------|----------------|
| bert-base-multilingual-cased | LoRA | 0.776978 | 7 | 0.817746 | 0.562237 |
| bert-base-multilingual-cased | classifier_only | 0.398082 | 1 | 0.767386 | 0.963990 |
| ruBert-base | LoRA | 0.868106 | 7 | 0.906475 | 0.350923 |
| ruBert-base | classifier_only | 0.776978 | 8 | 0.793765 | 0.592107 |
| rubert-tiny2 | Full Fine-tune | 0.858513 | 8 | 0.868106 | 0.438973 |
| rubert-tiny2 | LoRA | 0.810552 | 5 | 0.808153 | 0.532861 |
| rubert-tiny2 | classifier_only | 0.784173 | 1 | 0.803357 | 0.800923 |

### Графики обучения

![Кривые обучения](artifacts/learning_curves.png)

## Запуск сервиса

```bash
docker-compose up --build
```

## Интерфейс

Веб-интерфейс доступен по адресу: [http://localhost:8501](http://localhost:8501) (после запуска Docker)

![Streamlit UI](ui_screenshot.png)

## Структура проекта

```
review_service/
├── src/
│   ├── app.py           # FastAPI эндпоинты
│   ├── streamlit_app.py # Интерфейс
│   ├── tasks.py         # Celery задачи
│   └── model_loader.py  # Загрузка модели
├── artifacts/           # Папка с моделью (не в git)
├── docker-compose.yml
├── Dockerfile
└── requirements.txt
```

## API Endpoints

POST /predict — отправить отзыв на классификацию

GET /status/{task_id} — проверить статус задачи

GET /result/{task_id} — получить результат

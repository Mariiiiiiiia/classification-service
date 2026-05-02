# Review Classification Service

Сервис для классификации отзывов ресторанов на русском языке.

Используется модель **ruBert-base**, дообученная с использованием **LoRA** 

## Результаты экспериментов

### Сводная таблица

| Модель | Режим | Test Accuracy | Лучшая эпоха | Val Acc (max) | Val Loss (min) |
|--------|-------|---------------|--------------|---------------|----------------|
| bert-base-multilingual-cased | LoRA | 0.820144 | 11 | 0.863309 | 0.396448 |
| bert-base-multilingual-cased | classifier_only | 0.407674 | 2 | 0.676259 | 0.961733 |
| ruBert-base | LoRA | 0.880096 | 8 | 0.894484 | 0.408741 |
| ruBert-base | classifier_only | 0.793765 | 17 | 0.815348 | 0.499153 |
| rubert-tiny2 | Full Fine-tune | 0.853717 | 7 | 0.872902 | 0.412302 |
| rubert-tiny2 | LoRA | 0.817746 | 5 | 0.822542 | 0.487453 |
| rubert-tiny2 | classifier_only | 0.767386 | 3 | 0.800959 | 0.701105 |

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

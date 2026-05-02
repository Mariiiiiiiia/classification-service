import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from peft import PeftModel
from src.logger_config import logger
from src.settings import settings


class ModelService:
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self._load_model()

    def _load_model(self):
        with logger.contextualize(request_id="init", task_id="none", module = "loader"):
            logger.info(f"Загрузка модели из {settings.MODEL_PATH}")

            base_model = AutoModelForSequenceClassification.from_pretrained(
                settings.MODEL_PATH,
                num_labels=3
            )
            self.model = PeftModel.from_pretrained(base_model, settings.MODEL_PATH)
            self.tokenizer = AutoTokenizer.from_pretrained(settings.TOKENIZER_PATH)
            self.model.eval()

            logger.info("Модель загружена")

    def predict(self, text: str):

        inputs = self.tokenizer(text, return_tensors="pt", truncation=True, max_length=128)

        with torch.no_grad():
            outputs = self.model(**inputs)
            pred = torch.argmax(outputs.logits, dim=-1).item()

        label_map = {0: 1, 1: 3, 2: 5}
        result = label_map[pred]

        return {"status": "success", "prediction": result}


# Создаём экземпляр
model_service = ModelService()

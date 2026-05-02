import streamlit as st
import requests

st.set_page_config(page_title="Классификация отзывов", page_icon="⭐")

st.title("Классификация отзывов ресторанов")

API_URL = "http://api:8001"

st.header("1. Отправить отзыв")

text = st.text_area("Введите текст отзыва:", height=100, placeholder="Например: Отличный ресторан, очень вкусно!")

if st.button("Отправить"):
    if text.strip():
        try:
            response = requests.post(f"{API_URL}/predict", json={"text": text})
            data = response.json()
            task_id = data["task_id"]
            st.success(f"Задача отправлена! task_id: `{task_id}`")
            st.info("Сохраните этот ID для проверки статуса и результата")
        except Exception as e:
            st.error(f"Ошибка: {e}")
    else:
        st.warning("Введите текст")

st.divider()


st.header("2. Проверить статус задачи")

task_id_status = st.text_area("Введите task_id:", height=30, placeholder="Например: 00000000-0000-0000-0000-000000000000", key="status")

if st.button("Проверить статус", key="status_btn"):
    if task_id_status:
        try:
            response = requests.get(f"{API_URL}/status/{task_id_status}")
            data = response.json()

            status = data.get("status", "unknown")

            if status == "pending":
                st.info("Статус: pending (задача ожидает выполнения)")
            elif status == "processing":
                st.info("Статус: processing (задача выполняется)")
            elif status == "completed":
                st.success("Статус: completed (задача выполнена)")
            elif status == "failed":
                st.error("Статус: failed (ошибка выполнения)")
            elif status == "not_found":
                st.warning("Статус: not_found (задача не найдена)")
            else:
                st.write(f"**Статус:** {status}")

        except Exception as e:
            st.error(f"Ошибка: {e}")
    else:
        st.warning("Введите task_id")

st.divider()


st.header("3. Получить результат классификации")

task_id_result = st.text_area("Введите task_id:", height=30, placeholder="Например: 00000000-0000-0000-0000-000000000000", key="result")


if st.button("Получить результат", key="result_btn"):
    if task_id_result:
        try:
            response = requests.get(f"{API_URL}/result/{task_id_result}")

            if response.status_code == 404:
                st.warning("🔍 Результат не готов или задача не найдена")
            else:
                data = response.json()

                if data.get("status") == "success":
                    pred = data["prediction"]
                    if pred == 1:
                        st.error("Негативный отзыв (1)")
                    elif pred == 3:
                        st.warning("Нейтральный отзыв (3)")
                    else:
                        st.success("Позитивный отзыв (5)")
                    st.json(data)
                elif data.get("status") == "not_ready":
                    st.info("Результат ещё не готов, попробуйте позже")
                elif data.get("status") == "failed":
                    st.error("Ошибка выполнения задачи")
                elif data.get("status") == "not_found":
                    st.warning("Задача не найдена")
                else:
                    st.write(data)

        except Exception as e:
            st.error(f"Ошибка: {e}")
    else:
        st.warning("Введите task_id")


with st.expander("ℹ️ О сервисе"):
    st.markdown("""
    - **Модель**: ruBert-base + LoRA
    - **Точность**: 88.01%
    """)
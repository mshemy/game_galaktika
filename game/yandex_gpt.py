# game/yandex_gpt.py
import requests
import json
from django.conf import settings


def ask_yandex_gpt(prompt: str, system_prompt: str = "Ты полезный ассистент.") -> str:
    # 🔍 Проверка: если текст пустой — возвращаем ошибку сразу
    if not prompt or not prompt.strip():
        return "❌ Вопрос не может быть пустым. Напишите что-нибудь!"

    iam_token = settings.YANDEX_IAM_TOKEN
    folder_id = settings.YANDEX_FOLDER_ID
    model = getattr(settings, 'YANDEX_GPT_MODEL', 'yandexgpt-lite')

    model_uri = f'gpt://{folder_id}/{model}/latest'
    url = 'https://llm.api.cloud.yandex.net/foundationModels/v1/completion'

    headers = {
        'Content-Type': 'application/json',
        'Authorization': f'Bearer {iam_token}',
        'x-folder-id': folder_id,
    }

    # 🔍 Формируем messages безопасно
    messages = [{"role": "user", "text": prompt.strip()}]
    if system_prompt and system_prompt.strip():
        messages.insert(0, {"role": "system", "text": system_prompt.strip()})

    payload = {
        "modelUri": model_uri,
        "completionOptions": {
            "stream": False,
            "temperature": 0.6,
            "maxTokens": 1000,
        },
        "messages": messages  # ← Теперь точно не пустой
    }

    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)

        if response.status_code == 400:
            error_data = response.json().get('error', {})
            return f"❌ Ошибка API: {error_data.get('message', 'Неизвестная ошибка')}"
        elif response.status_code == 401:
            return "❌ IAM-токен истёк. Обновите его в settings.py"
        elif response.status_code == 403:
            return "❌ Нет прав. Проверьте роль ai.languageModels.user у сервисного аккаунта"

        response.raise_for_status()
        result = response.json()
        return result['result']['alternatives'][0]['message']['text']

    except requests.exceptions.RequestException as e:
        return f"❌ Ошибка соединения: {e}"
    except (KeyError, IndexError, TypeError) as e:
        return f"❌ Ошибка обработки ответа: {e}"
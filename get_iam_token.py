# get_iam_token.py
import json
import time
import jwt
import requests

KEY_FILE = 'authorized_key.json'  # Убедитесь, что файл лежит в корне проекта

try:
    with open(KEY_FILE, 'r', encoding='utf-8') as f:
        key_data = json.load(f)

    now = int(time.time())
    payload = {
        'aud': 'https://iam.api.cloud.yandex.net/iam/v1/tokens',
        'iss': key_data['service_account_id'],
        'iat': now,
        'exp': now + 3600
    }

    headers = {'kid': key_data['id'], 'alg': 'PS256'}
    signed_jwt = jwt.encode(payload, key_data['private_key'], algorithm='PS256', headers=headers)

    response = requests.post(
        'https://iam.api.cloud.yandex.net/iam/v1/tokens',
        json={'jwt': signed_jwt}
    )
    response.raise_for_status()

    token = response.json()['iamToken']
    print("✅ Скопируйте этот токен:")
    print(token)

except FileNotFoundError:
    print("❌ Файл key.json не найден! Положите его в корень проекта.")
except Exception as e:
    print(f"❌ Ошибка: {e}")
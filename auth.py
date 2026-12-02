# auth.py

import os
import jwt
import time
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.environ["APP_ID"]
INSTALLATION_ID = os.environ["INSTALLATION_ID"]
PRIVATE_KEY_PATH = os.environ["PRIVATE_KEY_PATH"]

def generate_jwt(app_id, private_key_path):
    with open(private_key_path, 'r') as f:
        private_key = f.read()

    now = int(time.time())
    payload = {
        'iat': now - 60,
        'exp': now + (10 * 60),
        'iss': app_id
    }

    return jwt.encode(payload, private_key, algorithm='RS256')

def get_installation_token(jwt_token, installation_id):
    headers = {
        'Authorization': f'Bearer {jwt_token}',
        'Accept': 'application/vnd.github+json'
    }

    url = f'https://api.github.com/app/installations/{installation_id}/access_tokens'
    response = requests.post(url, headers=headers)

    if response.status_code == 201:
        return response.json()['token']
    else:
        raise Exception(f"Erreur lors de l'obtention du token : {response.status_code} - {response.text}")

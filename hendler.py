import requests
import json

def handle(data):
    quest = ""
    if isinstance(data, str):
        quest = json.loads(data)['quest']
    else:
        quest = data['quest']
    max_tokens = 2000
    temperature = 0.2
    file = "3e7e447c-b126-4fea-9eac-d526f8f27174"

    url_for_token = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
    url_for_quest = "https://gigachat.devices.sberbank.ru/api/v1/chat/completions"

    payload_for_token = {
        'scope': 'GIGACHAT_API_PERS'
    }
    headers_for_token = {
        'Content-Type': 'application/x-www-form-urlencoded',
        'Accept': 'application/json',
        'RqUID': '6eea4772-877e-4cb9-a7f2-78c0090764e5',
        'Authorization': 'Basic YTIxNzlmNjQtN2Y5Ni00ZTQyLWFkOWEtMmNkMjYyMzkzNmQ1OmM2ZWE1MDRiLWRjYzQtNDA1Yi1hYWY3LTM4ZmE2NzRmNWY5MQ=='
    }

    response_for_token = requests.request("POST", url_for_token, headers=headers_for_token, data=payload_for_token, verify=False)
    response_for_token = response_for_token.json()

    token = response_for_token['access_token']  # Теперь у нас есть токен для запросов
    # print(token)

    headers_for_quest = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {token}"
    }
    payload_for_quest = {
        "model": "GigaChat",
        "messages": [
            {
                "role": "user",
                "content": quest,
                "attachments": [file]
            }
        ],
        "max_tokens": max_tokens,
        "temperature": temperature
    }

    response_for_quest = requests.post(url_for_quest, headers=headers_for_quest, json=payload_for_quest, verify=False)
    response_for_quest = response_for_quest.json()

    res = response_for_quest['choices'][0]['message']['content']
    # print(res)

    result = json.dumps({"res":res})  # возвращаемые значения.  {"название переменной": "значение"}
    return result
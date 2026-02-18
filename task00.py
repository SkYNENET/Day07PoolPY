import json

def load_json(filepath: str) -> dict:
    with open(filepath, 'r') as file:
        content= file.read()
        print(content[:100])
        data = json.loads(content)
    return data
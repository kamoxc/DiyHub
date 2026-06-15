import requests
import json

url = "http://localhost:11434/api/chat"





payload = {
    "model": "llama3.2",
    "messages": [{"role": "user", "content": "when was the moon landing"}]

}


reponse = requests.post(url, json=payload, stream=True)

if reponse.status_code == 200:

    print("streaming reponse from ollama")
    for line in reponse.iter_lines(decode_unicode=True):

        try:

            json_data = json.loads(line)

            if "message" in json_data and "content" in json_data["message"]:
                print(json_data["message"]["content"], end="")
        except json.JSONDecodeError:
            print("it failed")
    print()

else:
    print("shit fucked nigga")

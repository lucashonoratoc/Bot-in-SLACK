import os
from google.colab import userdata
os.environ["secretName"]=userdata.get('secretName')  #Should consider changing the secret name to OPENAI_API_KEY
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from openai import OpenAI
from google.colab import userdata
userdata.get('secretName') #Should consider changing the secret name to OPENAI_API_KEY

app_token='my-app-token' #Paste here the token at BASIC INFORMATION from SLACK
bot_token='my-bot-token' #Paste here the token at OAUTH AND PERMISSIONS from SLACK

def chat(query: str):
    chat_completion = openai_client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": query}],
    )
    return chat_completion.choices[0].message.content

@app.event("app_mention")
def handle_mentions(event, client, say):
    client.reactions_add(
    channel=event["channel"],
    timestamp=event["ts"],
    name="eyes",
    )

    response = chat(event["text"])
    client.chat_postMessage(
        channel=event["channel"],
        thread_ts=event["ts"],
        text=response,
        )

    client.reactions_remove(
        channel=event["channel"],
        timestamp=event["ts"],
        name="eyes",
    )
handler = SocketModeHandler(app,app_token)
handler.start()

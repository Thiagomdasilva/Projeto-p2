from fastapi import FastAPI
from pydantic import BaseModel
import pika
import json

app = FastAPI()

RABBITMQ_HOST = "rabbitmq"
QUEUE_NAME = "mensagens"

class Mensagem(BaseModel):
    nome: str
    texto: str

@app.post("/enviar")
def enviar_mensagem(msg: Mensagem):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME)

    mensagem_json = json.dumps(msg.dict())
    channel.basic_publish(exchange="", routing_key=QUEUE_NAME, body=mensagem_json)

    connection.close()
    return {"status": "Mensagem enviada", "conteúdo": msg.dict()}
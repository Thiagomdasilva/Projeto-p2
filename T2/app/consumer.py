import pika
import json
import time

RABBITMQ_HOST = "rabbitmq"
QUEUE_NAME = "mensagens"

def callback(ch, method, properties, body):
    mensagem = json.loads(body)
    print(f"📩 Nova mensagem recebida:")
    print(f"Nome: {mensagem['nome']}")
    print(f"Texto: {mensagem['texto']}")
    print("-" * 30)

def iniciar_consumidor():
    time.sleep(10)
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()
    channel.queue_declare(queue=QUEUE_NAME)
    channel.basic_consume(queue=QUEUE_NAME, on_message_callback=callback, auto_ack=True)
    print("👂 Aguardando mensagens. Pressione Ctrl+C para sair.")
    channel.start_consuming()

if __name__ == "__main__":
    iniciar_consumidor()

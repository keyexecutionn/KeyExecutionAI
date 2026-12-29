from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API KEY não encontrada no .env")

client = OpenAI(api_key=api_key)


def ask_ai(question, history):

    history.append({
        "role": "user",
        "content": question
    })

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=(
            "Você é a KeyExecution AI, uma inteligência artificial "
            "especializada em programação, Python, Linux e cibersegurança. "
            "Responda em português, explique conceitos tecnicamente "
            "e priorize segurança e aprendizado."
        ),
        input=history
    )

    answer = response.output_text

    history.append({
        "role": "assistant",
        "content": answer
    })

    return answer
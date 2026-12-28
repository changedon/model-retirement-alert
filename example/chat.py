# Replace this folder with your code. The model below is here to show what the workflow finds.
from openai import OpenAI

MODEL = "gpt-4o"


def answer(question: str) -> str:
    return OpenAI().responses.create(model=MODEL, input=question).output_text

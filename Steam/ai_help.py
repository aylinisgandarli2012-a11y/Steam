import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def ask_ai_recommendation(games_list, balance, user_wishes):
    catalog_text = ""
    for game in games_list:
        catalog_text += f"- {game.title} (Цена: {game.price} AZN)\n"

    prompt = (
        f"Ты консультант в магазине игр Steam. "
        f"Вот наш каталог игр:\n{catalog_text}\n"
        f"У покупателя на балансе {balance} AZN. "
        f"Его пожелания: '{user_wishes}'. "
        f"Посоветуй ему 1-2 игры ТОЛЬКО из нашего каталога, которые подходят под пожелания и бюджет. "
        f"Ответь коротко и дружелюбно на русском языке."
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f"Не удалось связаться с AI-помощником: {e}"
from openai import OpenAI
from .config import API_KEY, BASE_URL, MODEL_NAME

def get_client():
    return OpenAI(api_key=API_KEY, base_url=BASE_URL)

def chat_complete(user_content: str, temperature: float = 0.7) -> str:
    client = get_client()
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "คุณคือ AI ผู้ช่วยที่สุภาพและตรงประเด็น สั้นๆได้ใจความ"},
            {"role": "user", "content": user_content},
        ],
        temperature=temperature,
    )
    return resp.choices[0].message.content.strip()

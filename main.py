import sys
from tools.keywords import web_keywords
from tools.web_search import search_web
from tools.llm_client import chat_complete
from tools.nlp import clean_response
from tools.speech import recognize_speech, text_to_speech
from tools.mqtt_client import send_mqtt

def build_prompt(user_input: str) -> str:
    # If users asks for factual / fresh info, fetch web snippets
    if any(keyword in user_input.lower() for keyword in web_keywords):
        print("🧠 ตรวจพบว่าเป็นคำถามข้อมูลจริง → ค้นหาเว็บ 🔍")
        web_snippets = search_web(user_input)
        if web_snippets:
            web_info = "\n\n".join(web_snippets)
            user_input = (
                "📚 จากข้อมูลเว็บต่อไปนี้ ช่วยตอบคำถามนี้เป็นภาษาไทย:\n\n"
                f"{web_info}\n\n❓ คำถาม: {user_input}"
            )
        else:
            print("⚠️ ไม่พบข้อมูลที่เกี่ยวข้องจากเว็บ → ส่งคำถามต่อแบบไม่มีข้อมูลประกอบ")
    return user_input

def main():
    print("🤖 Typhoon Agent (Refactored)")
    while True:
        user_input = recognize_speech()
        if user_input is None:
            continue

        if "เปิดใช้งาน AD 69" in user_input:
            text_to_speech("เปิดใช้งานระเบิดนิวเคลียร์สำเร็จ")
            send_mqtt("1")
            continue
        if "ยกเลิก AD 69" in user_input:
            text_to_speech("ยกเลิกระเบิดนิวเคลียร์สำเร็จ")
            send_mqtt("0")
            continue

        if "ลาก่อน" in user_input:
            print("👋 บ๊ายบาย! แล้วพบกันใหม่")
            break
        prompt = build_prompt(user_input)
        try:
            response = chat_complete(prompt)
        except Exception as e:
            print(f"❌ ข้อผิดพลาดจาก API: {e}")
            continue
        if response:
            clean = clean_response(response)
            print(f"💬 Typhoon: {clean}")
            text_to_speech(clean)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 ออกจากโปรแกรม")
        sys.exit(0)

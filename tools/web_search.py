from googleapiclient.discovery import build
from .config import GOOGLE_API_KEY, SEARCH_ENGINE_ID

def search_web(query: str, max_results: int = 3):
    try:
        service = build("customsearch", "v1", developerKey=GOOGLE_API_KEY)
        res = service.cse().list(q=query, cx=SEARCH_ENGINE_ID, num=max_results).execute()
        snippets = []
        for item in res.get("items", []):
            title = item.get("title", "")
            snippet = item.get("snippet", "")
            link = item.get("link", "")
            snippets.append(f"🔗 {title}\n📄 {snippet}\n🌐 {link}")
        return snippets
    except Exception as e:
        print(f"⚠️ ไม่สามารถค้นหาข้อมูลเว็บได้: {e}")
        return []

import json
from datetime import datetime
from fastapi import FastAPI, Request

app = FastAPI()

@app.get("/")
def health():
    return {
        "status": "ok",
        "service": "yeastar-voicemail-render",
        "time": datetime.utcnow().isoformat()
    }

@app.post("/webhook/yeastar")
async def yeastar_webhook(request: Request):
    payload = await request.json()

    # Yeastar a veces manda msg como string JSON
    msg = payload.get("msg")

    if isinstance(msg, str):
        try:
            msg = json.loads(msg)
        except:
            msg = {"raw_msg": msg}

    print("\n==============================")
    print("📞 NUEVO EVENTO YEASTAR")
    print("==============================")
    print("Event ID:", payload.get("type"))
    print("Call ID:", msg.get("call_id"))
    print("Tipo:", msg.get("type"))
    print("Estado:", msg.get("status"))
    print("From:", msg.get("call_from"))
    print("To:", msg.get("call_to"))
    print("Recording:", msg.get("recording"))
    print("==============================\n")

    # Detectar voicemail saliente
    if msg.get("type") == "outbound" and msg.get("status") == "VOICEMAIL":
        print("🚨 DETECTADO: VOICEMAIL EN LLAMADA SALIENTE 🚨")

    return {"received": True}

from fastapi import FastAPI
from pydantic import BaseModel
from confluent_kafka import Producer
import json
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# ✅ Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # allow all (dev only)
    allow_credentials=True,
    allow_methods=["*"],        # allows OPTIONS, POST, etc.
    allow_headers=["*"],
)

producer = Producer({
    "bootstrap.servers": "localhost:19092",
    "linger.ms": 5
})

TOPIC = "clickstream"

class ClickEvent(BaseModel):
    product: str
    user_id: str
    timestamp: str

@app.post("/click")
def receive_click(event: ClickEvent):
    producer.produce(
        TOPIC,
        value=json.dumps(event.dict())
    )
    producer.flush()   # ✅ ensure delivery
    return {"status": 200, "message":json.dumps(event.dict())}

# 👇 Run with: python main.py
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "backend:app",
        host="0.0.0.0",
        port=8000,
        reload=True   # disable in prod
    )



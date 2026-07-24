from fastapi import FastAPI

from routers.channels import router as channel_router
from routers.messages import router as message_router
from routers.images import router as image_router

app = FastAPI(
    title="Medical Telegram Warehouse API",
    description="Analytics API for Ethiopian Medical Telegram Channels",
    version="1.0.0"
)

app.include_router(channel_router)
app.include_router(message_router)
app.include_router(image_router)


@app.get("/")
def root():
    return {
        "message": "Medical Telegram Warehouse API Running Successfully"
    }
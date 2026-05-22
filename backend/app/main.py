
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth_routes import router as auth_router
from app.routes.chatbot_routes import router as chatbot_router
from app.routes.transaction_routes import router as transaction_router
from app.routes.transfer_routes import router as transfer_router
from app.routes.voice_routes import router as voice_router

from app.config import settings


# ---------------------------------------------------
# FASTAPI APP
# ---------------------------------------------------

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.API_VERSION
)


# ---------------------------------------------------
# CORS SETTINGS
# ---------------------------------------------------

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)


# ---------------------------------------------------
# ROUTES
# ---------------------------------------------------

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    chatbot_router,
    prefix="/chatbot",
    tags=["Chatbot"]
)

app.include_router(
    transaction_router,
    prefix="/transactions",
    tags=["Transactions"]
)

app.include_router(
    transfer_router,
    prefix="/transfer",
    tags=["Transfer"]
)

app.include_router(
    voice_router,
    prefix="/voice",
    tags=["Voice Assistant"]
)


# ---------------------------------------------------
# ROOT API
# ---------------------------------------------------

@app.get("/")
async def home():

    return {
        "message": "AI Banking Assistant API Running Successfully"
    }


# ---------------------------------------------------
# HEALTH CHECK
# ---------------------------------------------------

@app.get("/health")
async def health_check():

    return {
        "status": "healthy",
        "app": settings.APP_NAME
    }


# ---------------------------------------------------
# START SERVER
# ---------------------------------------------------
#
# uvicorn app.main:app --reload
#
# Swagger:
# http://127.0.0.1:8000/docs
#


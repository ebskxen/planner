from fastapi import FastAPI
from contextlib import asynccontextmanager
from database.connection import Settings

settings = Settings()

@asynccontextmanager
async def lifespan(app: FastAPI):
    await settings.initialize_database()
    yield

app = FastAPI(lifespan=lifespan)

from routes.events import event_router
from routes.users import user_router

app.include_router(event_router, prefix="/event")
app.include_router(user_router, prefix="/user")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
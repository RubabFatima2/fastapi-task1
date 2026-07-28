
from fastapi import FastAPI

from app.routers.tasks import router as task_router
from app.repository.task_repository import initialize_database
from app.cache.redis import ping_redis
from app.supabase.client import supabase
from app.routers.auth import router as auth_router
from app.routers.public import router as public_router
from app.routers.protected import router as protected_router



app = FastAPI(
    title="Task Management API",
    version="1.0.0"
)


@app.on_event("startup")
async def startup():
    print("1. Starting startup...")
    print("2. Initializing database...")
    initialize_database()
    
    print("3. Database initialized.")
    print("4. Checking Redis...")
    print("✅ Connected to Supabase")

    if ping_redis():
        print("✅ Redis connected")
    else:
        print("❌ Redis connection failed")

app.include_router(auth_router)
app.include_router(task_router)
app.include_router(public_router)
app.include_router(protected_router)

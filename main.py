from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import redis.asyncio as redis
import uvicorn


# Production pattern: lifespan for connection pooling
@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.redis = redis.Redis(host='redis', port=6379, decode_responses=True)
    yield
    await app.state.redis.close()


app = FastAPI(
    title="Production FastAPI Template",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """Health check for load balancers / ECS"""
    try:
        await app.state.redis.ping()
        return {"status": "healthy", "redis": "connected"}
    except Exception:
        raise HTTPException(status_code=503, detail="Redis unavailable")


@app.get("/")
async def root():
    return {"message": "FastAPI production template", "users": "180K+"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

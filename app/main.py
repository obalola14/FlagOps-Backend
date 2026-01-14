from fastapi import FastAPI
from .api.v1.flags import router as flags_router

app = FastAPI(
    title="FlagOps Backend API",
    version="0.1.0",
)

@app.get("/health", tags=["system"])
def health():
    return {"status": "ok"}

app.include_router(flags_router, prefix="/api/v1")

from fastapi import FastAPI

from backend.routes.campaign import router as campaign_router
from backend.routes.content import router as content_router
from backend.routes.outreach import router as outreach_router

app = FastAPI(title="GrowthOps Phase 1")

app.include_router(campaign_router)
app.include_router(content_router)
app.include_router(outreach_router)

@app.get("/")
def home():
    return {"status": "ok"}

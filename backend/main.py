from fastapi import FastAPI
from backend.database import Base, engine
from backend.routes import content_routes, outreach_routes, analytics_routes

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Marketing Automation Phase 1")

app.include_router(content_routes.router)
app.include_router(outreach_routes.router)
app.include_router(analytics_routes.router)

from fastapi import FastAPI
from contextlib import asynccontextmanager
from database import create_tables
import uvicorn
from api import knowledge_route, agent_route, auth_route, tenant_auth
from fastapi.middleware.cors import CORSMiddleware
from core import settings

@asynccontextmanager
async def startup(app: FastAPI):
    # create_tables()
    print("Starting Multi-Tenant RAG Platform...")
    yield

app = FastAPI(title="Multi-Tenant RAG Platform", lifespan=startup)

origins = [
    settings.FRONTEND_URL
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health", status_code=200, tags=["Health"])
def health():
    return {
        "message": "all Ok buddy 🙃👍"
    }

app.include_router(knowledge_route)
app.include_router(agent_route)
app.include_router(auth_route)
app.include_router(tenant_auth)

if __name__ == "__main__":
    uvicorn.run("main:app", port=8000, host="127.0.0.1", reload=True)




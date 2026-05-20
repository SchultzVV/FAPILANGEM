from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.routers.health import router as health_router
from .core.logging import configure_logging

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Inicializações globais (conexões, clientes, warmup, etc.)
    configure_logging()
    yield
    # Tear-down (fechar conexões, flush, etc.)

app = FastAPI(title="FastAPI + uv + LangGraph (Gemini)", lifespan=lifespan)

# CORS básico (ajuste para sua origem)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(health_router)

# Dica: crie uma rota /generate que use services.langgraph.graph.run()
# para orquestrar query + chunks e chamar o Gemini.

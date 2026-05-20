# FastAPI + uv + LangGraph (Gemini)

Template mínimo com:
- FastAPI com rota `/health`
- Execução via `uv`
- Esqueleto para LangGraph + Gemini (prompt de long context)
- Scripts de dev/lint/test

## Requisitos
- https://github.com/astral-sh/uv
- Python 3.11+ (gerenciado pelo uv automaticamente)

## Rodando em dev
```bash
uv run uvicorn src.app.main:app --host 0.0.0.0 --port 8000 --reload
```

Health check:
```
GET http://localhost:8000/health
```

## Testes
```bash
uv run pytest -q
```

## Lint/format
```bash
./scripts/lint.sh
./scripts/format.sh
```

## Variáveis de ambiente
Copie `.env.example` para `.env` e ajuste:
- `GEMINI_API_KEY`
- `GEMINI_MODEL` (ex.: `gemini-1.5-pro-latest`)

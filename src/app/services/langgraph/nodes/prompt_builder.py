"""
Nó de construção de prompt para long context (Gemini).
A ideia é receber entradas grandes (chunks) e montar um prompt final
com instruções e contexto relevante.
"""
from typing import Dict, Any, List

SYSTEM_INSTRUCTIONS = """    Você é um orquestrador de contexto para o modelo Gemini.
Resuma, selecione e mantenha passagens relevantes, preservando estrutura e referências.
Respeite limites de tokens e responda de forma objetiva.
"""

def build_prompt(user_query: str, context_chunks: List[str]) -> str:
    header = SYSTEM_INSTRUCTIONS.strip()
    context = "\n\n".join(f"[CTX {{i+1}}]\n{{c}}" for i, c in enumerate(context_chunks))
    prompt = f"{header}\n\n[QUERY]\n{{user_query}}\n\n[CONTEXT]\n{{context}}\n\n[TAREFA]\nResponda à QUERY usando somente o CONTEXT quando possível. Se faltar informação, declare explicitamente."
    return prompt

def node(inputs: Dict[str, Any]) -> Dict[str, Any]:
    query: str = inputs.get("query", "")
    chunks: List[str] = inputs.get("chunks", [])
    prompt = build_prompt(query, chunks)
    return {"prompt": prompt}

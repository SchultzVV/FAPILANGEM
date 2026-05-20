"""
Grafo mínimo com dois nós: (1) prompt_builder -> (2) gemini
Use como base para evoluir a orquestração (rota dedicada, streaming, memória, etc).
"""
from typing import Dict, Any, List
from langgraph.graph import StateGraph

from .nodes import prompt_builder as pb
from .nodes import gemini

def build_graph():
    # estado minimalista
    class State(dict):
        query: str
        chunks: List[str]
        prompt: str
        output: str

    g = StateGraph(State)
    g.add_node("prompt_builder", pb.node)
    g.add_node("gemini", gemini.node)

    g.add_edge("prompt_builder", "gemini")
    g.set_entry_point("prompt_builder")
    g.set_finish_point("gemini")
    return g.compile()

def run(query: str, chunks: List[str]) -> Dict[str, Any]:
    graph = build_graph()
    state = {"query": query, "chunks": chunks}
    result = graph.invoke(state)
    return result

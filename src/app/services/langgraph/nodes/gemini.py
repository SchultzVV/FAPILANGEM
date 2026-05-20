"""
Nó de inferência com Gemini usando google-generativeai.
Requer variável de ambiente GEMINI_API_KEY.
"""
from typing import Dict, Any
import os
import google.generativeai as genai

def _client(model: str):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY não configurada")
    genai.configure(api_key=api_key)
    return genai.GenerativeModel(model)

def node(inputs: Dict[str, Any]) -> Dict[str, Any]:
    model_name: str = inputs.get("model", os.getenv("GEMINI_MODEL", "gemini-1.5-pro-latest"))
    prompt: str = inputs["prompt"]
    model = _client(model_name)
    resp = model.generate_content(prompt)
    text = resp.text or ""
    return {"output": text}

# src/custom_llm.py

from langchain.llms.base import LLM
from typing import Optional, List  # Import Optional and List
import requests

class LocalLLM(LLM):
    endpoint: str = "http://localhost:9000/generate"

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        payload = {
            "prompt": prompt,  # Adjust key if your API expects 'prompt' or 'inputs'
            "max_tokens": 100,  # Adjust max tokens as needed
            "stop": stop or []
        }
        response = requests.post(self.endpoint, json=payload)
        response.raise_for_status()
        result = response.json()
        # Adjust this if your server response differs
        return result.get("generated_text", "")

    @property
    def _llm_type(self) -> str:
        return "local-llm"

# src/custom_llm.py

import os
import requests
from langchain_core.language_models.llms import LLM
from typing import Optional, List, Any
from langchain_core.callbacks import CallbackManagerForLLMRun # New import

class LocalLLM(LLM):
    # This endpoint now points to your local model server
    # It reads from an environment variable set in docker-compose.yml
    endpoint: str = os.getenv("LLAMA_ENDPOINT", "http://localhost:8000") # Changed to use environment variable

    def _call(
        self, 
        prompt: str, 
        stop: Optional[List[str]] = None,
        run_manager: Optional[CallbackManagerForLLMRun] = None, # New parameter for LangChain compatibility
        **kwargs: Any,
    ) -> str:
        # The payload now needs to conform to the new API's chat completions format
        payload = {
            "model": "meta/llama-3.2-1b-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that generates multiple-choice questions>"
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_tokens": 100,
            "stop": stop or []
        }

        response = requests.post(self.endpoint + "/v1/chat/completions", json=payload) # Endpoint change
        response.raise_for_status()
        result = response.json()

        try:
            return result["choices"][0]["message"]["content"]
        except (KeyError, IndexError) as e:
            print(f"Error parsing API response: {e}")
            return ""

    @property
    def _llm_type(self) -> str:
        return "local-llama"

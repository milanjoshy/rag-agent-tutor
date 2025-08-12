# src/server.py

from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
from agent_tools import search_definitions, find_advanced_examples, generate_quiz_question
from custom_llm import LocalLLM
import uvicorn

app = FastAPI()

# This line was missing and caused the NameError
llm_model = LocalLLM()

class GenerationRequest(BaseModel):
    prompt: str
    max_tokens: Optional[int] = 100

@app.post("/generate")
async def generate_text(request: GenerationRequest):
    prompt = request.prompt.lower()

    if "define" in prompt or "what is" in prompt:
        results = search_definitions(request.prompt)
        return {"generated_text": "\n".join(results)}

    elif "harder problem" in prompt or "advanced" in prompt:
        results = find_advanced_examples(request.prompt)
        return {"generated_text": "\n".join(results)}

    elif "quiz" in prompt or "question" in prompt:
        question = generate_quiz_question(request.prompt)
        return {"generated_text": question}

    else:
        text = llm_model.invoke(request.prompt)
        return {"generated_text": text}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)

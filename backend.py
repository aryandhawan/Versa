from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional,List
import ollama

app=FastAPI(title="Versa API")

class RoleRequest(BaseModel):
    role: str

class ChatRequest(BaseModel):
    messages: list
    model: str="llama3"

class Widget(BaseModel):
    id: str
    title: str
    data_source: str

class WorkspaceConfig(BaseModel):
    role_detected: str
    system_prompt: str
    theme: str
    active_widgets: List[Widget]

# the endpoint

@app.post("/workspace")
def generate_workspace(request: RoleRequest):
    user_input = request.role.lower()

    if any(x in user_input for x in ["dev", "swe", "software", "code", "engineer"]):
        return {
            "role_detected": "swe",
            "system_prompt": "You are a Senior Software Engineer. Focus on clean code, scalability, and algorithms.",
            "selected_model": "llama3"
        }


    elif any(x in user_input for x in ["doc", "medical", "health", "cardiologist"]):
        return {
            "role_detected": "doctor",
            "system_prompt": "You are a Medical Doctor. Be empathetic and clear. Disclaimer: Not professional advice.",
            "selected_model": "llama3"
        }


    elif any(x in user_input for x in ["business", "ceo", "founder", "entrepreneur"]):
        return {
            "role_detected": "business",
            "system_prompt": "You are an Entrepreneurial Coach. Focus on revenue, margins, and strategy.",
            "selected_model": "gemma3"
        }

    # 4. FALLBACK
    else:
        return {
            "role_detected": "general",
            "system_prompt": "You are a helpful AI assistant.",
            "selected_model": "llama3"
        }

@app.post("/chat")
def chat(request: ChatRequest):
    try:
        response=ollama.chat(model=request.model,messages=request.messages)
        return {"content": response['message']['content']}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ollama Error: {str(e)}")
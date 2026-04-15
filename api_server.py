from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.messages import HumanMessage, AIMessage
from agent import run_agent

app = FastAPI(title="Financial Agent API")

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class HistoricMessage(BaseModel):
    role: str
    content: str

# Nouveau modèle pour D1
class AgentQuery(BaseModel):
    query: str
    history: Optional[List[HistoricMessage]] = None

@app.post("/api/agent/query")
async def agent_query(request: AgentQuery):
    """
    Endpoint principal pour interroger l'agent financier (Exigence D1).
    """
    try:
        # Reconstitution de l'historique LangChain
        chat_history = []
        if request.history:
            for msg in request.history:
                if msg.role == "user":
                    chat_history.append(HumanMessage(content=msg.content))
                elif msg.role in ("assistant", "ai"):
                    chat_history.append(AIMessage(content=msg.content))
        
        # Appel de l'agent
        result = run_agent(request.query, chat_history)
        
        # Réponse structurée JSON
        return {
            "status": "success",
            "query": request.query,
            "response": result['output'],
            "agent_metadata": {
                "model": "gpt-3.5-turbo",
                "database": "PostgreSQL"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/chat")
async def ask_agent_legacy(request: AgentQuery):
    """Ancien endpoint pour compatibilité."""
    chat_history = [] # Simplicité pour le legacy
    result = run_agent(request.query, chat_history)
    return {"reponse": result['output']}


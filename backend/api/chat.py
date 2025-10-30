from fastapi import APIRouter, HTTPException
from typing import List, Optional

from backend.models.schemas import ChatRequest, ChatResponse, ChatMessage
from backend.agent.scheduling_agent import SchedulingAgent

router = APIRouter()

# Initialize agent
agent = SchedulingAgent()

@router.post("/message")
async def chat_message(request: ChatRequest) -> ChatResponse:
    """
    Send a message to the scheduling agent
    """
    try:
        # Convert conversation history to proper format
        history = request.conversation_history or []
        
        # Get agent response
        response = await agent.process_message(
            user_message=request.message,
            conversation_history=history
        )
        
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chat error: {str(e)}")

@router.post("/reset")
async def reset_conversation():
    """Reset conversation state"""
    agent.reset_conversation()
    return {"status": "conversation reset"}

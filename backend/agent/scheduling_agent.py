import os
import json
from typing import List, Optional, Tuple
from datetime import datetime, timedelta

from backend.models.schemas import ChatMessage, ChatResponse
from backend.core.config import settings
from backend.rag.faq_rag import FAQRetriever
from backend.agent.prompts import SYSTEM_PROMPT, SCHEDULING_PROMPT, FAQ_PROMPT
from backend.tools.availability_tool import AvailabilityTool
from backend.tools.booking_tool import BookingTool

class SchedulingAgent:
    def __init__(self):
        self.conversation_history: List[ChatMessage] = []
        self.faq_retriever = FAQRetriever()
        self.availability_tool = AvailabilityTool()
        self.booking_tool = BookingTool()
        
        # Booking state tracking
        self.booking_state = {
            "reason_for_visit": None,
            "appointment_type": None,
            "preferred_date": None,
            "preferred_time": None,
            "patient_name": None,
            "patient_email": None,
            "patient_phone": None,
            "selected_slot": None,
            "stage": "greeting"  # greeting -> reason -> type -> date -> time -> info -> confirm -> booked
        }
        
        # Initialize LLM
        if settings.llm_provider == "openai":
            from openai import OpenAI
            self.llm_client = OpenAI(api_key=settings.openai_api_key)
        else:
            raise ValueError(f"Unsupported LLM provider: {settings.llm_provider}")
    
    async def process_message(self, user_message: str, conversation_history: List[ChatMessage]) -> ChatResponse:
        """Process user message and generate response"""
        
        # Update conversation history
        self.conversation_history = conversation_history
        self.conversation_history.append(ChatMessage(role="user", content=user_message))
        
        # Determine if this is an FAQ question or scheduling request
        is_faq = await self._is_faq_question(user_message)
        
        if is_faq:
            # Retrieve relevant FAQ information
            faq_context = self.faq_retriever.retrieve(user_message)
            response_text = await self._generate_faq_response(user_message, faq_context)
            action = "answer_faq"
            data = None
        else:
            # Process as scheduling request
            response_text, action, data = await self._process_scheduling(user_message)
        
        # Add assistant response to history
        assistant_message = ChatMessage(role="assistant", content=response_text)
        self.conversation_history.append(assistant_message)
        
        return ChatResponse(
            message=response_text,
            conversation_history=self.conversation_history,
            action=action,
            data=data
        )
    
    async def _is_faq_question(self, message: str) -> bool:
        """Determine if message is an FAQ question or scheduling request"""
        faq_keywords = [
            "insurance", "payment", "parking", "hours", "location", "address",
            "policy", "cancellation", "late", "bring", "prepare", "documents",
            "covid", "protocol", "accepted", "billing", "cost", "price", "directions",
            "phone", "contact", "open", "closed", "holiday", "break", "lunch"
        ]
        
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in faq_keywords)
    
    async def _generate_faq_response(self, question: str, faq_context: str) -> str:
        """Generate FAQ response using LLM"""
        prompt = FAQ_PROMPT.format(
            faq_context=faq_context,
            user_question=question
        )
        
        response = self.llm_client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
    
    async def _process_scheduling(self, user_message: str) -> Tuple[str, Optional[str], Optional[dict]]:
        """Process scheduling request with state machine"""
        
        # Extract information from user message
        await self._extract_booking_info(user_message)
        
        # Determine next action based on booking state
        response_text, action, data = await self._generate_scheduling_response(user_message)
        
        return response_text, action, data
    
    async def _extract_booking_info(self, user_message: str):
        """Extract booking information from user message"""
        message_lower = user_message.lower()
        
        # Extract appointment type
        if any(word in message_lower for word in ["consultation", "checkup", "general"]):
            self.booking_state["appointment_type"] = "general_consultation"
        elif any(word in message_lower for word in ["follow", "followup", "follow-up"]):
            self.booking_state["appointment_type"] = "follow_up"
        elif any(word in message_lower for word in ["physical", "exam", "examination"]):
            self.booking_state["appointment_type"] = "physical_exam"
        elif any(word in message_lower for word in ["specialist", "special"]):
            self.booking_state["appointment_type"] = "specialist_consultation"
        
        # Extract date preference
        date_preference = self.availability_tool.parse_date_preference(user_message)
        if date_preference:
            self.booking_state["preferred_date"] = date_preference
        
        # Extract time preference
        time_preference = self.availability_tool.parse_time_preference(user_message)
        if time_preference:
            self.booking_state["preferred_time"] = time_preference
        
        # Extract patient info (simple pattern matching)
        import re
        
        # Try to extract email
        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', user_message)
        if email_match:
            self.booking_state["patient_email"] = email_match.group()
        
        # Try to extract phone
        phone_match = re.search(r'(\+?1[-.\s]?)?$$?(\d{3})$$?[-.\s]?(\d{3})[-.\s]?(\d{4})', user_message)
        if phone_match:
            self.booking_state["patient_phone"] = phone_match.group()
        
        # Try to extract name (heuristic: capitalized words)
        name_match = re.search(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)\b', user_message)
        if name_match and len(name_match.group()) > 2:
            potential_name = name_match.group()
            # Avoid common words
            if potential_name not in ["I", "My", "The", "Please", "Thanks"]:
                self.booking_state["patient_name"] = potential_name
    
    async def _generate_scheduling_response(self, user_message: str) -> Tuple[str, Optional[str], Optional[dict]]:
        """Generate scheduling response based on current state"""
        
        # Build context for LLM
        history_text = "\n".join([
            f"{msg.role}: {msg.content}" 
            for msg in self.conversation_history[:-1]
        ])
        
        state_summary = self._summarize_booking_state()
        
        prompt = f"""{SCHEDULING_PROMPT}

Current Booking State:
{state_summary}

Generate a natural, empathetic response that:
1. Acknowledges what we know so far
2. Asks for missing information in a conversational way
3. Shows available slots if we have enough information
4. Confirms details before booking

Keep responses concise and friendly.""".format(
            conversation_history=history_text,
            user_message=user_message
        )
        
        response = self.llm_client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1000
        )
        
        response_text = response.choices[0].message.content
        
        # Determine action based on booking state
        action = None
        data = None
        
        if self.booking_state["appointment_type"] and self.booking_state["preferred_date"]:
            action = "show_slots"
            data = await self._prepare_slots_data()
        elif self.booking_state["patient_name"] and self.booking_state["patient_email"] and self.booking_state["patient_phone"]:
            action = "confirm_booking"
            data = self._prepare_confirmation_data()
        
        return response_text, action, data
    
    def _summarize_booking_state(self) -> str:
        """Summarize current booking state"""
        summary = []
        
        if self.booking_state["reason_for_visit"]:
            summary.append(f"- Reason: {self.booking_state['reason_for_visit']}")
        
        if self.booking_state["appointment_type"]:
            summary.append(f"- Type: {self.booking_state['appointment_type'].replace('_', ' ').title()}")
        
        if self.booking_state["preferred_date"]:
            summary.append(f"- Preferred Date: {self.booking_state['preferred_date']}")
        
        if self.booking_state["preferred_time"]:
            summary.append(f"- Preferred Time: {self.booking_state['preferred_time']}")
        
        if self.booking_state["patient_name"]:
            summary.append(f"- Name: {self.booking_state['patient_name']}")
        
        if self.booking_state["patient_email"]:
            summary.append(f"- Email: {self.booking_state['patient_email']}")
        
        if self.booking_state["patient_phone"]:
            summary.append(f"- Phone: {self.booking_state['patient_phone']}")
        
        return "\n".join(summary) if summary else "No information collected yet"
    
    async def _prepare_slots_data(self) -> dict:
        """Prepare available slots data"""
        if not self.booking_state["appointment_type"] or not self.booking_state["preferred_date"]:
            return {"slots": []}
        
        slots = await self.availability_tool.get_available_slots(
            self.booking_state["preferred_date"],
            self.booking_state["appointment_type"]
        )
        
        # Filter by time preference if available
        if self.booking_state["preferred_time"]:
            slots = self.availability_tool.filter_slots_by_preference(
                slots,
                self.booking_state["preferred_time"]
            )
        
        # Get top 5 available slots
        available_slots = [s for s in slots if s.available][:5]
        
        return {
            "date": self.booking_state["preferred_date"],
            "appointment_type": self.booking_state["appointment_type"],
            "slots": [
                {
                    "start_time": s.start_time,
                    "end_time": s.end_time,
                    "available": s.available
                }
                for s in available_slots
            ]
        }
    
    def _prepare_confirmation_data(self) -> dict:
        """Prepare booking confirmation data"""
        return {
            "appointment_type": self.booking_state["appointment_type"],
            "date": self.booking_state["preferred_date"],
            "time": self.booking_state["selected_slot"],
            "patient_name": self.booking_state["patient_name"],
            "patient_email": self.booking_state["patient_email"],
            "patient_phone": self.booking_state["patient_phone"],
            "reason": self.booking_state["reason_for_visit"]
        }
    
    def reset_conversation(self):
        """Reset conversation state"""
        self.conversation_history = []
        self.booking_state = {
            "reason_for_visit": None,
            "appointment_type": None,
            "preferred_date": None,
            "preferred_time": None,
            "patient_name": None,
            "patient_email": None,
            "patient_phone": None,
            "selected_slot": None,
            "stage": "greeting"
        }

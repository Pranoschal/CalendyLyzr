from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# Appointment Type Enum
class AppointmentType(str):
    GENERAL_CONSULTATION = "general_consultation"
    FOLLOW_UP = "follow_up"
    PHYSICAL_EXAM = "physical_exam"
    SPECIALIST_CONSULTATION = "specialist_consultation"

APPOINTMENT_DURATIONS = {
    AppointmentType.GENERAL_CONSULTATION: 30,
    AppointmentType.FOLLOW_UP: 15,
    AppointmentType.PHYSICAL_EXAM: 45,
    AppointmentType.SPECIALIST_CONSULTATION: 60,
}

# Patient Information
class PatientInfo(BaseModel):
    name: str
    email: EmailStr
    phone: str
    reason_for_visit: Optional[str] = None

# Available Time Slot
class TimeSlot(BaseModel):
    start_time: str
    end_time: str
    available: bool
    date: str

# Availability Response
class AvailabilityResponse(BaseModel):
    date: str
    appointment_type: str
    available_slots: List[TimeSlot]

# Booking Request
class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: PatientInfo
    reason: str

# Booking Confirmation
class BookingConfirmation(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    appointment_type: str
    date: str
    start_time: str
    end_time: str
    patient_name: str
    patient_email: str
    reason: str

# Chat Message
class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str

# Chat Request
class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[ChatMessage]] = None

# Chat Response
class ChatResponse(BaseModel):
    message: str
    conversation_history: List[ChatMessage]
    action: Optional[str] = None  # "show_slots", "confirm_booking", "answer_faq"
    data: Optional[dict] = None  # Additional data for actions

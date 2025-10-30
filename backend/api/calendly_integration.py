from fastapi import APIRouter, HTTPException
from datetime import datetime, timedelta
from typing import List
import json
import os

from backend.models.schemas import (
    AvailabilityResponse, 
    TimeSlot, 
    BookingRequest, 
    BookingConfirmation,
    AppointmentType,
    APPOINTMENT_DURATIONS
)

router = APIRouter()

# Mock data for doctor's schedule
DOCTOR_SCHEDULE = {
    "working_hours": {
        "start": "09:00",
        "end": "17:00"
    },
    "break_time": {
        "start": "12:00",
        "end": "13:00"
    },
    "booked_appointments": []
}

def generate_time_slots(date_str: str, appointment_type: str) -> List[TimeSlot]:
    """Generate available time slots for a given date and appointment type"""
    duration = APPOINTMENT_DURATIONS.get(appointment_type, 30)
    slots = []
    
    start_hour = 9
    end_hour = 17
    break_start = 12
    break_end = 13
    
    current_time = datetime.strptime(f"{date_str} {start_hour:02d}:00", "%Y-%m-%d %H:%M")
    end_time = datetime.strptime(f"{date_str} {end_hour:02d}:00", "%Y-%m-%d %H:%M")
    
    while current_time < end_time:
        slot_end = current_time + timedelta(minutes=duration)
        
        # Skip lunch break
        if not (current_time.hour >= break_start and current_time.hour < break_end):
            # Check if slot is already booked
            is_booked = any(
                appt["date"] == date_str and 
                appt["start_time"] == current_time.strftime("%H:%M")
                for appt in DOCTOR_SCHEDULE["booked_appointments"]
            )
            
            slots.append(TimeSlot(
                start_time=current_time.strftime("%H:%M"),
                end_time=slot_end.strftime("%H:%M"),
                available=not is_booked,
                date=date_str
            ))
        
        current_time += timedelta(minutes=30)
    
    return slots

@router.get("/availability")
async def get_availability(date: str, appointment_type: str):
    """
    Get available time slots for a specific date and appointment type
    Query params:
    - date: "2024-01-15"
    - appointment_type: "consultation" | "followup" | "physical" | "specialist"
    """
    try:
        # Validate date format
        datetime.strptime(date, "%Y-%m-%d")
        
        # Map appointment type names
        type_mapping = {
            "consultation": AppointmentType.GENERAL_CONSULTATION,
            "followup": AppointmentType.FOLLOW_UP,
            "physical": AppointmentType.PHYSICAL_EXAM,
            "specialist": AppointmentType.SPECIALIST_CONSULTATION,
        }
        
        mapped_type = type_mapping.get(appointment_type, AppointmentType.GENERAL_CONSULTATION)
        
        slots = generate_time_slots(date, mapped_type)
        
        return AvailabilityResponse(
            date=date,
            appointment_type=mapped_type,
            available_slots=slots
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=f"Invalid date format: {str(e)}")

@router.post("/book")
async def book_appointment(booking_request: BookingRequest) -> BookingConfirmation:
    """
    Create a new appointment booking
    """
    try:
        # Validate appointment type
        if booking_request.appointment_type not in APPOINTMENT_DURATIONS:
            raise HTTPException(status_code=400, detail="Invalid appointment type")
        
        # Check if slot is available
        slots = generate_time_slots(booking_request.date, booking_request.appointment_type)
        slot_available = any(
            slot.start_time == booking_request.start_time and slot.available
            for slot in slots
        )
        
        if not slot_available:
            raise HTTPException(status_code=409, detail="Selected time slot is not available")
        
        # Calculate end time
        duration = APPOINTMENT_DURATIONS[booking_request.appointment_type]
        start_dt = datetime.strptime(f"{booking_request.date} {booking_request.start_time}", "%Y-%m-%d %H:%M")
        end_dt = start_dt + timedelta(minutes=duration)
        
        # Create booking
        booking_id = f"APPT-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        confirmation_code = f"{booking_id[-6:]}"
        
        # Store booking
        DOCTOR_SCHEDULE["booked_appointments"].append({
            "booking_id": booking_id,
            "date": booking_request.date,
            "start_time": booking_request.start_time,
            "end_time": end_dt.strftime("%H:%M"),
            "appointment_type": booking_request.appointment_type,
            "patient": booking_request.patient.dict(),
            "reason": booking_request.reason
        })
        
        return BookingConfirmation(
            booking_id=booking_id,
            status="confirmed",
            confirmation_code=confirmation_code,
            appointment_type=booking_request.appointment_type,
            date=booking_request.date,
            start_time=booking_request.start_time,
            end_time=end_dt.strftime("%H:%M"),
            patient_name=booking_request.patient.name,
            patient_email=booking_request.patient.email,
            reason=booking_request.reason
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Booking failed: {str(e)}")

@router.get("/appointments")
async def get_appointments():
    """Get all booked appointments (for admin/testing)"""
    return {"appointments": DOCTOR_SCHEDULE["booked_appointments"]}

from typing import Optional
import httpx
from backend.models.schemas import BookingRequest, BookingConfirmation, PatientInfo

class BookingTool:
    """Tool for creating appointment bookings"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    async def book_appointment(
        self,
        appointment_type: str,
        date: str,
        start_time: str,
        patient_name: str,
        patient_email: str,
        patient_phone: str,
        reason: str
    ) -> Optional[BookingConfirmation]:
        """
        Create a new appointment booking
        
        Args:
            appointment_type: Type of appointment
            date: Date in YYYY-MM-DD format
            start_time: Start time in HH:MM format
            patient_name: Patient's full name
            patient_email: Patient's email
            patient_phone: Patient's phone number
            reason: Reason for visit
        
        Returns:
            BookingConfirmation object or None if booking failed
        """
        try:
            booking_request = BookingRequest(
                appointment_type=appointment_type,
                date=date,
                start_time=start_time,
                patient=PatientInfo(
                    name=patient_name,
                    email=patient_email,
                    phone=patient_phone,
                    reason_for_visit=reason
                ),
                reason=reason
            )
            
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/api/calendly/book",
                    json=booking_request.dict()
                )
                response.raise_for_status()
                data = response.json()
                return BookingConfirmation(**data)
        except Exception as e:
            print(f"Error booking appointment: {e}")
            return None
    
    def validate_patient_info(
        self,
        name: Optional[str],
        email: Optional[str],
        phone: Optional[str]
    ) -> tuple[bool, str]:
        """
        Validate patient information
        
        Args:
            name: Patient's name
            email: Patient's email
            phone: Patient's phone
        
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not name or len(name.strip()) < 2:
            return False, "Please provide a valid name"
        
        if not email or "@" not in email:
            return False, "Please provide a valid email address"
        
        if not phone or len(phone.replace("-", "").replace(" ", "")) < 10:
            return False, "Please provide a valid phone number"
        
        return True, ""
    
    def format_confirmation_message(self, confirmation: BookingConfirmation) -> str:
        """
        Format booking confirmation into a readable message
        
        Args:
            confirmation: BookingConfirmation object
        
        Returns:
            Formatted confirmation message
        """
        return f"""
Your appointment has been successfully confirmed!

Confirmation Details:
- Confirmation Code: {confirmation.confirmation_code}
- Date: {confirmation.date}
- Time: {confirmation.start_time} - {confirmation.end_time}
- Type: {confirmation.appointment_type.replace('_', ' ').title()}
- Reason: {confirmation.reason}

Patient Information:
- Name: {confirmation.patient_name}
- Email: {confirmation.patient_email}

A confirmation email has been sent to {confirmation.patient_email}.

Please arrive 10-15 minutes early. If you need to reschedule or cancel, 
please call us at +1-555-123-4567 with at least 24 hours notice.
"""

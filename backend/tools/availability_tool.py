from typing import List, Optional
from datetime import datetime, timedelta
import httpx
from backend.models.schemas import TimeSlot, AppointmentType, APPOINTMENT_DURATIONS

class AvailabilityTool:
    """Tool for checking appointment availability"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
    
    async def get_available_slots(
        self, 
        date: str, 
        appointment_type: str
    ) -> List[TimeSlot]:
        """
        Get available time slots for a specific date and appointment type
        
        Args:
            date: Date in format YYYY-MM-DD
            appointment_type: Type of appointment (consultation, followup, physical, specialist)
        
        Returns:
            List of available TimeSlot objects
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.base_url}/api/calendly/availability",
                    params={
                        "date": date,
                        "appointment_type": appointment_type
                    }
                )
                response.raise_for_status()
                data = response.json()
                return [TimeSlot(**slot) for slot in data["available_slots"]]
        except Exception as e:
            print(f"Error fetching availability: {e}")
            return []
    
    async def get_next_available_dates(
        self, 
        appointment_type: str,
        num_days: int = 7
    ) -> List[dict]:
        """
        Get next available dates with slot counts
        
        Args:
            appointment_type: Type of appointment
            num_days: Number of days to check ahead
        
        Returns:
            List of dates with available slot information
        """
        available_dates = []
        today = datetime.now()
        
        for i in range(1, num_days + 1):
            check_date = today + timedelta(days=i)
            date_str = check_date.strftime("%Y-%m-%d")
            
            slots = await self.get_available_slots(date_str, appointment_type)
            available_slots = [s for s in slots if s.available]
            
            if available_slots:
                available_dates.append({
                    "date": date_str,
                    "day_name": check_date.strftime("%A"),
                    "num_slots": len(available_slots),
                    "first_slot": available_slots[0].start_time if available_slots else None
                })
        
        return available_dates
    
    def parse_date_preference(self, user_input: str) -> Optional[str]:
        """
        Parse user's date preference and return YYYY-MM-DD format
        
        Args:
            user_input: User's date preference (e.g., "tomorrow", "next Monday", "Jan 15")
        
        Returns:
            Date string in YYYY-MM-DD format or None if unable to parse
        """
        today = datetime.now()
        user_input_lower = user_input.lower().strip()
        
        # Handle relative dates
        if "tomorrow" in user_input_lower:
            return (today + timedelta(days=1)).strftime("%Y-%m-%d")
        elif "today" in user_input_lower:
            return today.strftime("%Y-%m-%d")
        elif "next week" in user_input_lower:
            return (today + timedelta(days=7)).strftime("%Y-%m-%d")
        elif "this week" in user_input_lower:
            # Return next available weekday
            for i in range(1, 6):
                check_date = today + timedelta(days=i)
                if check_date.weekday() < 5:  # Monday-Friday
                    return check_date.strftime("%Y-%m-%d")
        
        # Try to parse specific dates
        date_formats = ["%Y-%m-%d", "%m/%d/%Y", "%m-%d-%Y", "%B %d", "%b %d"]
        for fmt in date_formats:
            try:
                parsed = datetime.strptime(user_input_lower, fmt)
                if parsed.year == 1900:  # Year not specified
                    parsed = parsed.replace(year=today.year)
                    if parsed < today:
                        parsed = parsed.replace(year=today.year + 1)
                return parsed.strftime("%Y-%m-%d")
            except ValueError:
                continue
        
        return None
    
    def parse_time_preference(self, user_input: str) -> Optional[str]:
        """
        Parse user's time preference
        
        Args:
            user_input: User's time preference (e.g., "morning", "2pm", "afternoon")
        
        Returns:
            Time period or specific time
        """
        user_input_lower = user_input.lower().strip()
        
        if "morning" in user_input_lower:
            return "morning"
        elif "afternoon" in user_input_lower:
            return "afternoon"
        elif "evening" in user_input_lower:
            return "evening"
        elif "early" in user_input_lower:
            return "early"
        elif "late" in user_input_lower:
            return "late"
        
        # Try to parse specific times
        import re
        time_match = re.search(r'(\d{1,2}):?(\d{2})?\s*(am|pm)?', user_input_lower)
        if time_match:
            hour = int(time_match.group(1))
            minute = int(time_match.group(2)) if time_match.group(2) else 0
            period = time_match.group(3)
            
            if period == "pm" and hour != 12:
                hour += 12
            elif period == "am" and hour == 12:
                hour = 0
            
            return f"{hour:02d}:{minute:02d}"
        
        return None
    
    def filter_slots_by_preference(
        self, 
        slots: List[TimeSlot], 
        time_preference: Optional[str]
    ) -> List[TimeSlot]:
        """
        Filter time slots based on user's time preference
        
        Args:
            slots: List of available slots
            time_preference: Time preference (morning, afternoon, specific time)
        
        Returns:
            Filtered list of slots
        """
        if not time_preference:
            return slots
        
        filtered = []
        for slot in slots:
            if not slot.available:
                continue
            
            hour = int(slot.start_time.split(":")[0])
            
            if time_preference == "morning" and 9 <= hour < 12:
                filtered.append(slot)
            elif time_preference == "afternoon" and 12 <= hour < 17:
                filtered.append(slot)
            elif time_preference == "evening" and hour >= 17:
                filtered.append(slot)
            elif time_preference == "early" and hour < 12:
                filtered.append(slot)
            elif time_preference == "late" and hour >= 14:
                filtered.append(slot)
            elif ":" in time_preference:  # Specific time
                if slot.start_time == time_preference:
                    filtered.append(slot)
        
        return filtered

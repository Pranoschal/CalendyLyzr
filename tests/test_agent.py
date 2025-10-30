import pytest
import asyncio
from backend.agent.scheduling_agent import SchedulingAgent
from backend.models.schemas import ChatMessage
from backend.tools.availability_tool import AvailabilityTool
from backend.tools.booking_tool import BookingTool

@pytest.fixture
def agent():
    return SchedulingAgent()

@pytest.fixture
def availability_tool():
    return AvailabilityTool()

@pytest.fixture
def booking_tool():
    return BookingTool()

# Agent Tests
@pytest.mark.asyncio
async def test_agent_initialization(agent):
    """Test agent initialization"""
    assert agent is not None
    assert len(agent.conversation_history) == 0
    assert agent.booking_state["stage"] == "greeting"

@pytest.mark.asyncio
async def test_faq_detection(agent):
    """Test FAQ question detection"""
    # Test FAQ questions
    faq_questions = [
        "What insurance do you accept?",
        "What are your hours?",
        "Where is the clinic located?",
        "What's your cancellation policy?"
    ]
    
    for question in faq_questions:
        is_faq = await agent._is_faq_question(question)
        assert is_faq == True, f"Failed to detect FAQ: {question}"
    
    # Test scheduling questions
    scheduling_questions = [
        "I need to schedule an appointment",
        "I'd like to book a consultation",
        "Can I see the doctor tomorrow?"
    ]
    
    for question in scheduling_questions:
        is_faq = await agent._is_faq_question(question)
        assert is_faq == False, f"Incorrectly detected as FAQ: {question}"

@pytest.mark.asyncio
async def test_conversation_reset(agent):
    """Test conversation reset"""
    agent.conversation_history.append(ChatMessage(role="user", content="Hello"))
    agent.booking_state["patient_name"] = "John Doe"
    
    agent.reset_conversation()
    
    assert len(agent.conversation_history) == 0
    assert agent.booking_state["patient_name"] is None
    assert agent.booking_state["stage"] == "greeting"

@pytest.mark.asyncio
async def test_booking_state_extraction(agent):
    """Test booking information extraction"""
    await agent._extract_booking_info("I need a general consultation tomorrow afternoon")
    
    assert agent.booking_state["appointment_type"] == "general_consultation"
    assert agent.booking_state["preferred_date"] is not None
    assert agent.booking_state["preferred_time"] == "afternoon"

# Availability Tool Tests
def test_date_preference_parsing(availability_tool):
    """Test date preference parsing"""
    # Test relative dates
    tomorrow = availability_tool.parse_date_preference("tomorrow")
    assert tomorrow is not None
    
    today = availability_tool.parse_date_preference("today")
    assert today is not None
    
    # Test specific dates
    specific_date = availability_tool.parse_date_preference("2024-01-15")
    assert specific_date == "2024-01-15"

def test_time_preference_parsing(availability_tool):
    """Test time preference parsing"""
    # Test time periods
    assert availability_tool.parse_time_preference("morning") == "morning"
    assert availability_tool.parse_time_preference("afternoon") == "afternoon"
    assert availability_tool.parse_time_preference("evening") == "evening"
    
    # Test specific times
    time = availability_tool.parse_time_preference("2:30 pm")
    assert time == "14:30"

def test_patient_info_validation(booking_tool):
    """Test patient information validation"""
    # Valid info
    is_valid, msg = booking_tool.validate_patient_info(
        "John Doe",
        "john@example.com",
        "555-123-4567"
    )
    assert is_valid == True
    
    # Invalid name
    is_valid, msg = booking_tool.validate_patient_info(
        "J",
        "john@example.com",
        "555-123-4567"
    )
    assert is_valid == False
    
    # Invalid email
    is_valid, msg = booking_tool.validate_patient_info(
        "John Doe",
        "invalid-email",
        "555-123-4567"
    )
    assert is_valid == False
    
    # Invalid phone
    is_valid, msg = booking_tool.validate_patient_info(
        "John Doe",
        "john@example.com",
        "123"
    )
    assert is_valid == False

def test_confirmation_message_formatting(booking_tool):
    """Test confirmation message formatting"""
    from backend.models.schemas import BookingConfirmation
    
    confirmation = BookingConfirmation(
        booking_id="APPT-20240115120000",
        status="confirmed",
        confirmation_code="120000",
        appointment_type="general_consultation",
        date="2024-01-15",
        start_time="14:00",
        end_time="14:30",
        patient_name="John Doe",
        patient_email="john@example.com",
        reason="Annual checkup"
    )
    
    message = booking_tool.format_confirmation_message(confirmation)
    assert "John Doe" in message
    assert "2024-01-15" in message
    assert "14:00" in message
    assert "120000" in message

# Integration Tests
@pytest.mark.asyncio
async def test_full_booking_flow(agent):
    """Test complete booking flow"""
    # Simulate user messages
    messages = [
        "I need to schedule an appointment",
        "I've been having headaches",
        "Tomorrow afternoon would be great",
        "My name is John Doe, email is john@example.com, phone is 555-123-4567"
    ]
    
    for msg in messages:
        response = await agent.process_message(msg, agent.conversation_history)
        assert response is not None
        assert len(response.conversation_history) > 0

@pytest.mark.asyncio
async def test_faq_during_booking(agent):
    """Test FAQ question during booking process"""
    # Start booking
    await agent.process_message("I want to schedule an appointment", agent.conversation_history)
    
    # Ask FAQ question
    response = await agent.process_message("What insurance do you accept?", agent.conversation_history)
    assert response.action == "answer_faq"
    
    # Continue booking
    response = await agent.process_message("I have Blue Cross", agent.conversation_history)
    assert response is not None

@pytest.mark.asyncio
async def test_no_available_slots_handling(agent):
    """Test handling when no slots are available"""
    # This would require mocking the availability tool
    # For now, just verify the agent handles the scenario gracefully
    response = await agent.process_message(
        "Can I see the doctor at 3 AM?",
        agent.conversation_history
    )
    assert response is not None

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

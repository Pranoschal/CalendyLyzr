import pytest
from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_get_availability():
    """Test availability endpoint"""
    response = client.get(
        "/api/calendly/availability",
        params={
            "date": "2024-01-15",
            "appointment_type": "consultation"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "available_slots" in data
    assert "date" in data

def test_get_availability_invalid_date():
    """Test availability with invalid date"""
    response = client.get(
        "/api/calendly/availability",
        params={
            "date": "invalid-date",
            "appointment_type": "consultation"
        }
    )
    assert response.status_code == 400

def test_book_appointment():
    """Test booking endpoint"""
    booking_data = {
        "appointment_type": "general_consultation",
        "date": "2024-01-15",
        "start_time": "10:00",
        "patient": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+1-555-0100"
        },
        "reason": "Annual checkup"
    }
    
    response = client.post("/api/calendly/book", json=booking_data)
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "confirmed"
    assert "booking_id" in data
    assert "confirmation_code" in data

def test_book_appointment_invalid_type():
    """Test booking with invalid appointment type"""
    booking_data = {
        "appointment_type": "invalid_type",
        "date": "2024-01-15",
        "start_time": "10:00",
        "patient": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+1-555-0100"
        },
        "reason": "Annual checkup"
    }
    
    response = client.post("/api/calendly/book", json=booking_data)
    assert response.status_code == 400

def test_get_appointments():
    """Test getting all appointments"""
    response = client.get("/api/calendly/appointments")
    assert response.status_code == 200
    data = response.json()
    assert "appointments" in data

if __name__ == "__main__":
    pytest.main([__file__, "-v"])

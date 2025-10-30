# Setup Guide - Medical Appointment Scheduling Agent

## Prerequisites

- Python 3.10 or higher
- Node.js 16 or higher
- npm or yarn
- OpenAI API key
- Git

## Backend Setup

### 1. Clone Repository
\`\`\`bash
git clone <repository-url>
cd appointment-scheduling-agent
\`\`\`

### 2. Create Python Virtual Environment
\`\`\`bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
\`\`\`

### 3. Install Python Dependencies
\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 4. Configure Environment Variables
\`\`\`bash
cp .env.example .env
\`\`\`

Edit `.env` with your configuration:
\`\`\`
LLM_PROVIDER=openai
LLM_MODEL=gpt-4-turbo
OPENAI_API_KEY=your_openai_api_key_here
USE_MOCK_CALENDLY=true
VECTOR_DB=chromadb
VECTOR_DB_PATH=./data/vectordb
CLINIC_NAME=HealthCare Plus Clinic
CLINIC_PHONE=+1-555-123-4567
TIMEZONE=America/New_York
BACKEND_PORT=8000
FRONTEND_PORT=3000
\`\`\`

### 5. Create Data Directory
\`\`\`bash
mkdir -p data
\`\`\`

### 6. Run Backend
\`\`\`bash
python -m backend.main
\`\`\`

The backend will start on `http://localhost:8000`

### 7. Verify Backend
Open your browser and visit: `http://localhost:8000/health`

You should see:
\`\`\`json
{"status": "healthy", "service": "Medical Appointment Scheduling Agent"}
\`\`\`

## Frontend Setup

### 1. Navigate to Frontend Directory
\`\`\`bash
cd frontend
\`\`\`

### 2. Install Dependencies
\`\`\`bash
npm install
\`\`\`

### 3. Start Development Server
\`\`\`bash
npm start
\`\`\`

The frontend will open at `http://localhost:3000`

## Running Tests

### Backend Tests
\`\`\`bash
# Install pytest
pip install pytest pytest-asyncio

# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_agent.py -v

# Run with coverage
pytest tests/ --cov=backend
\`\`\`

### Frontend Tests
\`\`\`bash
cd frontend
npm test
\`\`\`

## API Documentation

### Chat Endpoints

#### Send Message
\`\`\`
POST /api/chat/message
Content-Type: application/json

{
  "message": "I need to schedule an appointment",
  "conversation_history": [
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "I need to schedule an appointment"}
  ]
}

Response:
{
  "message": "I'd be happy to help! What's the main reason for your visit?",
  "conversation_history": [...],
  "action": "show_slots",
  "data": {
    "slots": [...]
  }
}
\`\`\`

#### Reset Conversation
\`\`\`
POST /api/chat/reset

Response:
{
  "status": "conversation reset"
}
\`\`\`

### Calendly Endpoints

#### Get Availability
\`\`\`
GET /api/calendly/availability?date=2024-01-15&appointment_type=consultation

Response:
{
  "date": "2024-01-15",
  "appointment_type": "general_consultation",
  "available_slots": [
    {
      "start_time": "09:00",
      "end_time": "09:30",
      "available": true,
      "date": "2024-01-15"
    },
    ...
  ]
}
\`\`\`

#### Book Appointment
\`\`\`
POST /api/calendly/book
Content-Type: application/json

{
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

Response:
{
  "booking_id": "APPT-20240115100000",
  "status": "confirmed",
  "confirmation_code": "100000",
  "appointment_type": "general_consultation",
  "date": "2024-01-15",
  "start_time": "10:00",
  "end_time": "10:30",
  "patient_name": "John Doe",
  "patient_email": "john@example.com",
  "reason": "Annual checkup"
}
\`\`\`

#### Get All Appointments
\`\`\`
GET /api/calendly/appointments

Response:
{
  "appointments": [
    {
      "booking_id": "APPT-20240115100000",
      "date": "2024-01-15",
      "start_time": "10:00",
      "end_time": "10:30",
      "appointment_type": "general_consultation",
      "patient": {...},
      "reason": "Annual checkup"
    },
    ...
  ]
}
\`\`\`

## Troubleshooting

### Backend Connection Failed
- Ensure backend is running: `python -m backend.main`
- Check if port 8000 is available
- Verify firewall settings

### OpenAI API Error
- Verify API key in `.env` file
- Check API key has sufficient credits
- Ensure API key has correct permissions

### ChromaDB Error
- Delete `data/vectordb` directory and restart
- Ensure `data` directory exists
- Check disk space availability

### Frontend Not Loading
- Clear browser cache
- Ensure backend is running
- Check browser console for errors
- Verify CORS settings

## Production Deployment

### Backend Deployment (AWS EC2)
\`\`\`bash
# Install dependencies
sudo apt-get update
sudo apt-get install python3.10 python3-pip

# Clone and setup
git clone <repository-url>
cd appointment-scheduling-agent
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with production values

# Run with gunicorn
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 backend.main:app
\`\`\`

### Frontend Deployment (Vercel)
\`\`\`bash
cd frontend
npm run build
# Deploy to Vercel
vercel deploy
\`\`\`

## Next Steps

1. Customize clinic information in `data/clinic_info.json`
2. Add more FAQ entries
3. Integrate with real Calendly API
4. Add email notifications
5. Implement appointment reminders
6. Add multi-language support
7. Deploy to production

## Support

For issues or questions:
- Check the README.md for detailed documentation
- Review test files for usage examples
- Check backend logs for errors
- Contact support@healthcareplusClinic.com

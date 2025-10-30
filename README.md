# Medical Appointment Scheduling Agent

An intelligent conversational agent that helps patients schedule medical appointments through natural language interaction. The system integrates with Calendly (or mock implementation) to manage availability and bookings.

## Features

- **Conversational Scheduling**: Natural language interface for booking appointments
- **FAQ Knowledge Base**: RAG-powered system to answer clinic-related questions
- **Smart Slot Recommendation**: Intelligent suggestions based on patient preferences
- **Multiple Appointment Types**: Support for different consultation types with varying durations
- **Context Switching**: Seamlessly handle FAQ questions during booking process
- **Error Handling**: Graceful handling of edge cases and API failures

## Tech Stack

- **Backend**: FastAPI (Python 3.10+)
- **LLM**: OpenAI GPT-4 Turbo (configurable)
- **Vector Database**: ChromaDB for FAQ embeddings
- **Calendar API**: Mock Calendly implementation (real API support available)
- **Frontend**: React with chat interface

## Project Structure

\`\`\`
appointment-scheduling-agent/
├── README.md
├── .env.example
├── requirements.txt
├── backend/
│   ├── main.py
│   ├── core/
│   │   └── config.py
│   ├── agent/
│   │   ├── scheduling_agent.py
│   │   └── prompts.py
│   ├── rag/
│   │   ├── faq_rag.py
│   │   ├── embeddings.py
│   │   └── vector_store.py
│   ├── api/
│   │   ├── chat.py
│   │   └── calendly_integration.py
│   └── models/
│       └── schemas.py
├── frontend/
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       └── components/
│           ├── ChatInterface.jsx
│           └── AppointmentConfirmation.jsx
├── data/
│   └── clinic_info.json
└── tests/
    └── test_agent.py
\`\`\`

## Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 16+
- OpenAI API key

### Backend Setup

1. Clone the repository:
\`\`\`bash
git clone <repository-url>
cd appointment-scheduling-agent
\`\`\`

2. Create virtual environment:
\`\`\`bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
\`\`\`

3. Install dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

4. Configure environment variables:
\`\`\`bash
cp .env.example .env
# Edit .env with your API keys and configuration
\`\`\`

5. Run the backend:
\`\`\`bash
python -m backend.main
\`\`\`

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to frontend directory:
\`\`\`bash
cd frontend
\`\`\`

2. Install dependencies:
\`\`\`bash
npm install
\`\`\`

3. Start development server:
\`\`\`bash
npm start
\`\`\`

The frontend will be available at `http://localhost:3000`

## API Endpoints

### Chat Endpoints

- `POST /api/chat/message` - Send message to scheduling agent
- `POST /api/chat/reset` - Reset conversation state

### Calendly Integration Endpoints

- `GET /api/calendly/availability?date=2024-01-15&appointment_type=consultation` - Get available slots
- `POST /api/calendly/book` - Create appointment booking
- `GET /api/calendly/appointments` - Get all booked appointments

## Appointment Types

- **General Consultation** (30 min): Routine checkups and general health concerns
- **Follow-up** (15 min): Follow-up visits after previous appointments
- **Physical Exam** (45 min): Comprehensive physical examinations
- **Specialist Consultation** (60 min): Specialized medical consultations

## System Design

### Conversation Flow

1. **Greeting & Understanding**: Agent greets patient and understands reason for visit
2. **Appointment Type Recommendation**: Suggests appropriate appointment type
3. **Availability Check**: Shows available time slots based on preferences
4. **Information Collection**: Gathers patient details (name, email, phone)
5. **Confirmation**: Confirms all details before booking
6. **Booking**: Creates appointment via Calendly API

### RAG Pipeline

- FAQ data is loaded from `data/clinic_info.json`
- Text is split into chunks and embedded using OpenAI embeddings
- Embeddings are stored in ChromaDB vector database
- User queries are embedded and matched against FAQ database
- Top-k relevant documents are retrieved and used for response generation

### Tool Calling Strategy

The agent uses tool calling to:
- Check availability: `get_availability(date, appointment_type)`
- Book appointments: `book_appointment(booking_details)`
- Retrieve FAQ information: `retrieve_faq(query)`

### Context Switching

The system maintains conversation history and can:
- Detect FAQ questions during booking process
- Answer FAQ without losing booking context
- Resume booking after FAQ answer
- Handle multiple context switches gracefully

## Scheduling Logic

- **Time Preferences**: Considers morning/afternoon preferences
- **Date Flexibility**: Handles ASAP vs specific date requests
- **Duration Matching**: Matches appointment type with appropriate time slot
- **Conflict Prevention**: Prevents double-booking
- **Business Hours**: Respects clinic hours and lunch breaks

## Edge Cases Handled

- No available slots: Offers alternatives and suggests calling office
- API failures: Graceful degradation with user-friendly messages
- Ambiguous time references: Clarifies specific times
- Invalid inputs: Validates dates and times
- User changes mind: Allows restart without confusion

## Testing

Run tests with:
\`\`\`bash
pytest tests/
\`\`\`

### Example Conversations

#### Successful Booking
\`\`\`
User: I need to see the doctor
Agent: I'd be happy to help! What's the main reason for your visit today?

User: I've been having headaches
Agent: I understand. For persistent headaches, I'd recommend a general consultation (30 minutes). Does that sound appropriate?

User: Yes, that works
Agent: Perfect! When would you like to come in? Do you have a preference for morning or afternoon?

User: Afternoon this week
Agent: Let me check our afternoon availability this week. I have these options:
- Tomorrow at 2:00 PM
- Wednesday at 3:30 PM
- Thursday at 1:00 PM
- Friday at 2:30 PM

User: Wednesday at 3:30
Agent: Excellent! Before I confirm, I'll need a few details...
[Collects information and confirms booking]
\`\`\`

#### FAQ During Booking
\`\`\`
User: I want to book an appointment
Agent: I'd be happy to help! What brings you in today?

User: Actually, what insurance do you accept?
Agent: Great question! We accept most major insurance providers including Blue Cross Blue Shield, Aetna, Cigna, UnitedHealthcare, and Medicare.

User: Great, I have Blue Cross. Now let me schedule a checkup
Agent: Perfect! Now for your checkup...
[Continues with scheduling]
\`\`\`

## Configuration

### Environment Variables

- `LLM_PROVIDER`: LLM provider (default: openai)
- `LLM_MODEL`: Model name (default: gpt-4-turbo)
- `OPENAI_API_KEY`: OpenAI API key
- `VECTOR_DB`: Vector database type (default: chromadb)
- `VECTOR_DB_PATH`: Path to vector database
- `CLINIC_NAME`: Clinic name
- `CLINIC_PHONE`: Clinic phone number
- `TIMEZONE`: Clinic timezone
- `BACKEND_PORT`: Backend port (default: 8000)
- `FRONTEND_PORT`: Frontend port (default: 3000)

## Future Enhancements

- Real Calendly API integration
- Email confirmation notifications
- SMS reminders
- Appointment rescheduling and cancellation
- Multi-language support
- Integration with EHR systems
- Analytics and reporting

## License

MIT

## Support

For issues or questions, please contact support@healthcareplusClinic.com or call +1-555-123-4567

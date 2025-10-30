# Medical Appointment Scheduling Agent - Architecture

## System Overview

The Medical Appointment Scheduling Agent is a full-stack application that uses conversational AI to help patients schedule medical appointments. The system integrates with Calendly (or a mock implementation) to manage availability and bookings.

## Architecture Diagram

\`\`\`
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (React)                          │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  ChatInterface Component                                 │   │
│  │  - Message History Display                              │   │
│  │  - User Input Form                                      │   │
│  │  - TimeSlotSelector (conditional)                       │   │
│  │  - AppointmentConfirmation Modal (conditional)          │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              ↓                                    │
│                    HTTP/REST API Calls                           │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                    Backend (FastAPI)                             │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  API Layer                                               │   │
│  │  ├── /api/chat/message (POST)                           │   │
│  │  ├── /api/chat/reset (POST)                            │   │
│  │  ├── /api/calendly/availability (GET)                  │   │
│  │  ├── /api/calendly/book (POST)                         │   │
│  │  └── /api/calendly/appointments (GET)                  │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Scheduling Agent (Core Logic)                           │   │
│  │  ├── Conversation State Management                       │   │
│  │  ├── Booking State Machine                              │   │
│  │  ├── Information Extraction                             │   │
│  │  └── LLM Integration (OpenAI)                           │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Tool Layer                                              │   │
│  │  ├── AvailabilityTool                                   │   │
│  │  │   ├── get_available_slots()                          │   │
│  │  │   ├── parse_date_preference()                        │   │
│  │  │   ├── parse_time_preference()                        │   │
│  │  │   └── filter_slots_by_preference()                   │   │
│  │  └── BookingTool                                        │   │
│  │      ├── book_appointment()                             │   │
│  │      ├── validate_patient_info()                        │   │
│  │      └── format_confirmation_message()                  │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  RAG System (FAQ Knowledge Base)                         │   │
│  │  ├── FAQRetriever                                       │   │
│  │  ├── ChromaDB Vector Store                              │   │
│  │  └── OpenAI Embeddings                                  │   │
│  └──────────────────────────────────────────────────────────┘   │
│                              ↓                                    │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │  Calendly Integration                                    │   │
│  │  ├── Mock Calendly API                                  │   │
│  │  ├── Availability Management                            │   │
│  │  └── Booking Management                                 │   │
│  └──────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
\`\`\`

## Component Details

### Frontend Components

#### ChatInterface
- Main container component
- Manages conversation history
- Handles message sending and receiving
- Conditionally renders TimeSlotSelector and AppointmentConfirmation
- Communicates with backend via HTTP

#### ChatMessage
- Displays individual messages
- Differentiates between user and assistant messages
- Applies appropriate styling

#### TimeSlotSelector
- Grid-based display of available time slots
- Allows user to select preferred slot
- Filters slots based on availability

#### AppointmentConfirmation
- Modal form for collecting patient information
- Validates input (name, email, phone)
- Submits confirmation to backend

### Backend Components

#### SchedulingAgent
**Responsibilities:**
- Maintains conversation history
- Manages booking state machine
- Extracts information from user messages
- Determines FAQ vs scheduling requests
- Generates contextual responses using LLM
- Orchestrates tool calling

**State Machine Stages:**
1. `greeting` - Initial greeting
2. `reason` - Understanding reason for visit
3. `type` - Determining appointment type
4. `date` - Selecting date
5. `time` - Selecting time
6. `info` - Collecting patient information
7. `confirm` - Confirming details
8. `booked` - Appointment confirmed

#### AvailabilityTool
**Responsibilities:**
- Fetches available time slots from Calendly API
- Parses user date preferences (tomorrow, next Monday, etc.)
- Parses user time preferences (morning, afternoon, specific times)
- Filters slots based on preferences
- Handles date/time validation

#### BookingTool
**Responsibilities:**
- Creates appointments via Calendly API
- Validates patient information
- Formats confirmation messages
- Handles booking errors gracefully

#### FAQRetriever (RAG System)
**Responsibilities:**
- Loads FAQ data from JSON file
- Creates embeddings using OpenAI
- Stores embeddings in ChromaDB
- Retrieves relevant FAQ information based on queries
- Provides context for LLM responses

#### Calendly Integration
**Endpoints:**
- `GET /api/calendly/availability` - Get available slots
- `POST /api/calendly/book` - Create booking
- `GET /api/calendly/appointments` - Get all bookings

**Mock Implementation:**
- Simulates doctor's schedule (9 AM - 5 PM, lunch 12-1 PM)
- Generates 30-minute slots
- Tracks booked appointments
- Prevents double-booking

## Conversation Flow

### Phase 1: Understanding Needs
\`\`\`
User: "I need to see the doctor"
Agent: "I'd be happy to help! What's the main reason for your visit?"
\`\`\`

### Phase 2: Appointment Type Recommendation
\`\`\`
User: "I've been having headaches"
Agent: "I recommend a general consultation (30 minutes). Does that work?"
\`\`\`

### Phase 3: Date/Time Selection
\`\`\`
User: "Afternoon this week"
Agent: "Here are available slots: [shows slots]"
\`\`\`

### Phase 4: Information Collection
\`\`\`
Agent: "Before I confirm, I need your name, email, and phone number"
\`\`\`

### Phase 5: Confirmation
\`\`\`
Agent: "Your appointment is confirmed for [date] at [time]. Confirmation code: [code]"
\`\`\`

## Context Switching: FAQ During Booking

\`\`\`
User: "I want to book an appointment"
Agent: "What brings you in today?"

User: "Actually, what insurance do you accept?"
Agent: [Answers FAQ from RAG system]

User: "Great, I have Blue Cross. Now let me schedule"
Agent: [Resumes booking process with context maintained]
\`\`\`

## Data Flow

### Booking Request Flow
\`\`\`
Frontend Input
    ↓
ChatInterface Component
    ↓
HTTP POST /api/chat/message
    ↓
SchedulingAgent.process_message()
    ↓
Extract Information
    ↓
Determine Action (FAQ vs Scheduling)
    ↓
If FAQ: FAQRetriever.retrieve() → LLM Response
If Scheduling: AvailabilityTool → BookingTool → Calendly API
    ↓
Generate Response
    ↓
Return ChatResponse with action and data
    ↓
Frontend Renders Response + Optional UI (slots, confirmation)
\`\`\`

### Appointment Booking Flow
\`\`\`
User Selects Time Slot
    ↓
TimeSlotSelector Component
    ↓
AppointmentConfirmation Modal Opens
    ↓
User Enters Patient Information
    ↓
Form Validation
    ↓
HTTP POST /api/calendly/book
    ↓
BookingTool.book_appointment()
    ↓
Calendly API Creates Booking
    ↓
Return BookingConfirmation
    ↓
Display Confirmation Message
\`\`\`

## Error Handling

### API Errors
- Backend returns appropriate HTTP status codes
- Frontend displays user-friendly error messages
- Graceful degradation if Calendly API unavailable

### Validation Errors
- Patient information validated on frontend and backend
- Date/time validation prevents invalid bookings
- Appointment type validation ensures correct duration

### Edge Cases
- No available slots: Offer alternatives or suggest calling
- Ambiguous time references: Ask for clarification
- User changes mind: Allow restart without confusion
- API failures: Suggest contacting clinic directly

## Technology Stack

### Frontend
- React 18.2
- Axios for HTTP requests
- CSS3 for styling
- No external UI library (custom components)

### Backend
- FastAPI 0.104
- Python 3.10+
- OpenAI API for LLM
- ChromaDB for vector storage
- LangChain for RAG

### External Services
- OpenAI (GPT-4 Turbo)
- Calendly API (or mock implementation)

## Security Considerations

1. **CORS**: Configured to allow frontend requests
2. **Input Validation**: All user inputs validated
3. **Email Validation**: RFC-compliant email validation
4. **Phone Validation**: Basic phone number format validation
5. **API Keys**: Stored in environment variables
6. **No Sensitive Data**: Patient info not logged or stored permanently

## Performance Optimizations

1. **Lazy Loading**: Components load on demand
2. **Message Virtualization**: Only visible messages rendered
3. **Debounced Input**: Prevents excessive API calls
4. **Caching**: FAQ embeddings cached in ChromaDB
5. **Async Operations**: Non-blocking API calls

## Scalability Considerations

1. **Stateless Backend**: Can be horizontally scaled
2. **Database**: ChromaDB can be replaced with cloud-based vector DB
3. **LLM**: Can switch providers or use local models
4. **Calendly**: Real API integration for production
5. **Session Management**: Can add Redis for distributed sessions

## Testing Strategy

### Unit Tests
- Agent logic and state management
- Tool functions (date parsing, validation)
- API endpoint responses

### Integration Tests
- Full booking flow
- FAQ during booking
- Error scenarios

### Manual Testing
- Conversation quality
- UI responsiveness
- Edge case handling

## Deployment

### Development
\`\`\`bash
# Backend
python -m backend.main

# Frontend
npm start
\`\`\`

### Production
- Backend: Deploy to cloud (AWS, GCP, Azure)
- Frontend: Deploy to CDN (Vercel, Netlify)
- Database: Use managed ChromaDB or Pinecone
- LLM: Use OpenAI API or self-hosted model

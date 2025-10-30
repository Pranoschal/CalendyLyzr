export default function ArchitecturePage() {
  return (
    <main className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900">System Architecture</h1>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Architecture Overview</h2>

          <div className="prose prose-sm max-w-none">
            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">Frontend Layer (React)</h3>
            <ul className="list-disc pl-6 space-y-2 text-gray-700">
              <li>ChatInterface - Main container managing conversation state</li>
              <li>ChatMessage - Individual message display component</li>
              <li>TimeSlotSelector - Grid-based slot selection UI</li>
              <li>AppointmentConfirmation - Modal form for patient information</li>
            </ul>

            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">Backend Layer (FastAPI)</h3>
            <ul className="list-disc pl-6 space-y-2 text-gray-700">
              <li>API Routes - REST endpoints for chat and calendly operations</li>
              <li>SchedulingAgent - Core conversational logic with state management</li>
              <li>AvailabilityTool - Date/time parsing and slot filtering</li>
              <li>BookingTool - Appointment creation and validation</li>
              <li>FAQRetriever - RAG system for knowledge base queries</li>
            </ul>

            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">Data Flow</h3>
            <p className="text-gray-700">
              User message → Frontend → HTTP POST to Backend → SchedulingAgent processes → Tools execute → LLM generates
              response → Response returned to Frontend → UI updates
            </p>

            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">State Management</h3>
            <p className="text-gray-700">
              The agent maintains a booking state machine with stages: greeting → reason → type → date → time → info →
              confirm → booked. Conversation history is preserved across turns for context awareness.
            </p>

            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">RAG System</h3>
            <p className="text-gray-700">
              FAQ data is loaded from JSON, split into chunks, embedded using OpenAI embeddings, and stored in ChromaDB.
              User queries are embedded and matched against the vector store for retrieval.
            </p>

            <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">Tool Calling</h3>
            <p className="text-gray-700">
              The agent uses two main tools: AvailabilityTool for checking slots and BookingTool for creating
              appointments. Tools are called based on conversation context and user intent.
            </p>
          </div>
        </div>

        <div className="bg-blue-50 border-l-4 border-blue-500 p-6 rounded-lg">
          <p className="text-blue-900">
            For detailed architecture diagrams and component descriptions, see the ARCHITECTURE.md file in the project
            root.
          </p>
        </div>
      </div>
    </main>
  )
}

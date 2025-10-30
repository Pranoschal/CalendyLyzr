import Link from "next/link"

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900">Medical Appointment Scheduling Agent</h1>
          <p className="text-gray-600 mt-2">HealthCare Plus Clinic - Intelligent Conversational Booking System</p>
        </div>
      </header>

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Welcome to the Medical Appointment Scheduling Agent</h2>
          <p className="text-gray-700 mb-6 leading-relaxed">
            This is a full-stack application that demonstrates an intelligent conversational agent for scheduling
            medical appointments. The system uses natural language processing, RAG (Retrieval-Augmented Generation), and
            tool calling to provide a seamless booking experience.
          </p>

          <div className="bg-blue-50 border-l-4 border-blue-500 p-4 mb-6">
            <p className="text-blue-900 font-semibold mb-2">Project Structure:</p>
            <p className="text-blue-800 text-sm">
              This project consists of a <strong>FastAPI backend</strong> (Python) and a <strong>React frontend</strong>
              , running as separate services. This is NOT a Next.js application - this page is just a landing page to
              document the project.
            </p>
          </div>
        </div>

        {/* Quick Start */}
        <div className="grid md:grid-cols-2 gap-8 mb-8">
          {/* Backend Setup */}
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h3 className="text-xl font-bold text-gray-900 mb-4">Backend Setup</h3>
            <div className="space-y-3 text-sm">
              <p className="text-gray-700">
                <strong>Technology:</strong> FastAPI (Python 3.10+)
              </p>
              <p className="text-gray-700">
                <strong>Port:</strong> 8000
              </p>
              <div className="bg-gray-100 p-3 rounded font-mono text-xs overflow-x-auto">
                <p className="text-gray-800">python -m venv venv</p>
                <p className="text-gray-800">source venv/bin/activate</p>
                <p className="text-gray-800">pip install -r requirements.txt</p>
                <p className="text-gray-800">cp .env.example .env</p>
                <p className="text-gray-800">python -m backend.main</p>
              </div>
              <p className="text-gray-600 text-xs">
                ✓ Health check: <code className="bg-gray-100 px-2 py-1 rounded">http://localhost:8000/health</code>
              </p>
            </div>
          </div>

          {/* Frontend Setup */}
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h3 className="text-xl font-bold text-gray-900 mb-4">Frontend Setup</h3>
            <div className="space-y-3 text-sm">
              <p className="text-gray-700">
                <strong>Technology:</strong> React 18.2
              </p>
              <p className="text-gray-700">
                <strong>Port:</strong> 3000
              </p>
              <div className="bg-gray-100 p-3 rounded font-mono text-xs overflow-x-auto">
                <p className="text-gray-800">cd frontend</p>
                <p className="text-gray-800">npm install</p>
                <p className="text-gray-800">npm start</p>
              </div>
              <p className="text-gray-600 text-xs">
                ✓ Access: <code className="bg-gray-100 px-2 py-1 rounded">http://localhost:3000</code>
              </p>
            </div>
          </div>
        </div>

        {/* Features */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Key Features</h3>
          <div className="grid md:grid-cols-2 gap-6">
            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">Natural Conversation</h4>
                <p className="text-gray-600 text-sm">Empathetic, context-aware dialogue flow</p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">RAG System</h4>
                <p className="text-gray-600 text-sm">FAQ knowledge base with ChromaDB embeddings</p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">Tool Calling</h4>
                <p className="text-gray-600 text-sm">Availability checking and booking operations</p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">Context Switching</h4>
                <p className="text-gray-600 text-sm">Seamless FAQ handling during booking</p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">Multiple Appointment Types</h4>
                <p className="text-gray-600 text-sm">General, Follow-up, Physical, Specialist</p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="flex items-center justify-center h-8 w-8 rounded-md bg-blue-500 text-white">✓</div>
              </div>
              <div>
                <h4 className="font-semibold text-gray-900">Error Handling</h4>
                <p className="text-gray-600 text-sm">Graceful edge case management</p>
              </div>
            </div>
          </div>
        </div>

        {/* Tech Stack */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Technology Stack</h3>
          <div className="grid md:grid-cols-3 gap-6">
            <div>
              <h4 className="font-semibold text-gray-900 mb-3">Backend</h4>
              <ul className="space-y-2 text-sm text-gray-700">
                <li>• FastAPI 0.104</li>
                <li>• Python 3.10+</li>
                <li>• OpenAI GPT-4 Turbo</li>
                <li>• ChromaDB</li>
                <li>• LangChain</li>
              </ul>
            </div>

            <div>
              <h4 className="font-semibold text-gray-900 mb-3">Frontend</h4>
              <ul className="space-y-2 text-sm text-gray-700">
                <li>• React 18.2</li>
                <li>• Axios</li>
                <li>• CSS3</li>
                <li>• Responsive Design</li>
                <li>• Custom Components</li>
              </ul>
            </div>

            <div>
              <h4 className="font-semibold text-gray-900 mb-3">Integration</h4>
              <ul className="space-y-2 text-sm text-gray-700">
                <li>• Mock Calendly API</li>
                <li>• OpenAI Embeddings</li>
                <li>• REST API</li>
                <li>• CORS Enabled</li>
                <li>• Async Operations</li>
              </ul>
            </div>
          </div>
        </div>

        {/* Appointment Types */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Supported Appointment Types</h3>
          <div className="grid md:grid-cols-2 gap-6">
            <div className="border-l-4 border-blue-500 pl-4">
              <h4 className="font-semibold text-gray-900">General Consultation</h4>
              <p className="text-gray-600 text-sm">30 minutes - Routine checkups and general health concerns</p>
            </div>

            <div className="border-l-4 border-green-500 pl-4">
              <h4 className="font-semibold text-gray-900">Follow-up</h4>
              <p className="text-gray-600 text-sm">15 minutes - Follow-up visits after previous appointments</p>
            </div>

            <div className="border-l-4 border-purple-500 pl-4">
              <h4 className="font-semibold text-gray-900">Physical Exam</h4>
              <p className="text-gray-600 text-sm">45 minutes - Comprehensive physical examinations</p>
            </div>

            <div className="border-l-4 border-orange-500 pl-4">
              <h4 className="font-semibold text-gray-900">Specialist Consultation</h4>
              <p className="text-gray-600 text-sm">60 minutes - Specialized medical consultations</p>
            </div>
          </div>
        </div>

        {/* Documentation Links */}
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h3 className="text-xl font-bold text-gray-900 mb-6">Documentation</h3>
          <div className="grid md:grid-cols-3 gap-4">
            <Link
              href="/docs/architecture"
              className="block p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition"
            >
              <h4 className="font-semibold text-gray-900 mb-2">Architecture</h4>
              <p className="text-gray-600 text-sm">System design and component overview</p>
            </Link>

            <Link
              href="/docs/setup"
              className="block p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition"
            >
              <h4 className="font-semibold text-gray-900 mb-2">Setup Guide</h4>
              <p className="text-gray-600 text-sm">Installation and configuration instructions</p>
            </Link>

            <Link
              href="/docs/examples"
              className="block p-4 border border-gray-200 rounded-lg hover:border-blue-500 hover:bg-blue-50 transition"
            >
              <h4 className="font-semibold text-gray-900 mb-2">Examples</h4>
              <p className="text-gray-600 text-sm">Conversation examples and use cases</p>
            </Link>
          </div>
        </div>

        {/* Important Notes */}
        <div className="bg-yellow-50 border-l-4 border-yellow-500 p-6 rounded-lg">
          <h3 className="font-bold text-yellow-900 mb-3">Important Notes</h3>
          <ul className="space-y-2 text-sm text-yellow-800">
            <li>
              • <strong>Backend Required:</strong> The React frontend requires the FastAPI backend to be running on port
              8000
            </li>
            <li>
              • <strong>Environment Variables:</strong> Add your OpenAI API key to the <code>.env</code> file before
              running the backend
            </li>
            <li>
              • <strong>CORS Enabled:</strong> The backend allows requests from localhost:3000 by default
            </li>
            <li>
              • <strong>Mock Calendly:</strong> Uses a mock implementation by default. Real Calendly API integration
              available with configuration
            </li>
            <li>
              • <strong>Database:</strong> ChromaDB stores FAQ embeddings locally in <code>data/vectordb</code>
            </li>
          </ul>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-gray-900 text-gray-300 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="grid md:grid-cols-3 gap-8 mb-8">
            <div>
              <h4 className="font-semibold text-white mb-3">Project</h4>
              <p className="text-sm">Medical Appointment Scheduling Agent with AI-powered conversation</p>
            </div>
            <div>
              <h4 className="font-semibold text-white mb-3">Contact</h4>
              <p className="text-sm">HealthCare Plus Clinic</p>
              <p className="text-sm">Phone: +1-555-123-4567</p>
            </div>
            <div>
              <h4 className="font-semibold text-white mb-3">Resources</h4>
              <ul className="space-y-1 text-sm">
                <li>
                  <a href="#" className="hover:text-white">
                    GitHub Repository
                  </a>
                </li>
                <li>
                  <a href="#" className="hover:text-white">
                    API Documentation
                  </a>
                </li>
              </ul>
            </div>
          </div>
          <div className="border-t border-gray-800 pt-8 text-center text-sm">
            <p>Medical Appointment Scheduling Agent © 2025. All rights reserved.</p>
          </div>
        </div>
      </footer>
    </main>
  )
}

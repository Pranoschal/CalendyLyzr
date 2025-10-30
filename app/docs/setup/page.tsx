export default function SetupPage() {
  return (
    <main className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900">Setup Guide</h1>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="bg-white rounded-lg shadow-lg p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Installation Instructions</h2>

          <div className="space-y-8">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-3">Prerequisites</h3>
              <ul className="list-disc pl-6 space-y-2 text-gray-700">
                <li>Python 3.10 or higher</li>
                <li>Node.js 16 or higher</li>
                <li>npm or yarn</li>
                <li>OpenAI API key</li>
                <li>Git</li>
              </ul>
            </div>

            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-3">Backend Setup</h3>
              <div className="bg-gray-100 p-4 rounded font-mono text-sm overflow-x-auto space-y-1">
                <p>python -m venv venv</p>
                <p>source venv/bin/activate # On Windows: venv\Scripts\activate</p>
                <p>pip install -r requirements.txt</p>
                <p>cp .env.example .env</p>
                <p># Edit .env with your OpenAI API key</p>
                <p>python -m backend.main</p>
              </div>
              <p className="text-gray-600 text-sm mt-2">Backend runs on http://localhost:8000</p>
            </div>

            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-3">Frontend Setup</h3>
              <div className="bg-gray-100 p-4 rounded font-mono text-sm overflow-x-auto space-y-1">
                <p>cd frontend</p>
                <p>npm install</p>
                <p>npm start</p>
              </div>
              <p className="text-gray-600 text-sm mt-2">Frontend runs on http://localhost:3000</p>
            </div>

            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-3">Environment Variables</h3>
              <div className="bg-gray-100 p-4 rounded font-mono text-sm overflow-x-auto space-y-1">
                <p>LLM_PROVIDER=openai</p>
                <p>LLM_MODEL=gpt-4-turbo</p>
                <p>OPENAI_API_KEY=your_key_here</p>
                <p>USE_MOCK_CALENDLY=true</p>
                <p>VECTOR_DB=chromadb</p>
                <p>CLINIC_NAME=HealthCare Plus Clinic</p>
              </div>
            </div>

            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-3">Verify Installation</h3>
              <p className="text-gray-700 mb-2">Check backend health:</p>
              <div className="bg-gray-100 p-4 rounded font-mono text-sm">curl http://localhost:8000/health</div>
              <p className="text-gray-700 mt-4 mb-2">Expected response:</p>
              <div className="bg-gray-100 p-4 rounded font-mono text-sm">
                {`{"status": "healthy", "service": "Medical Appointment Scheduling Agent"}`}
              </div>
            </div>
          </div>
        </div>

        <div className="bg-yellow-50 border-l-4 border-yellow-500 p-6 rounded-lg">
          <p className="text-yellow-900">
            For detailed troubleshooting and production deployment instructions, see the SETUP_GUIDE.md file in the
            project root.
          </p>
        </div>
      </div>
    </main>
  )
}

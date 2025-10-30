"use client"

import { useState, useEffect } from "react"
import ChatInterface from "./components/ChatInterface"
import "./App.css"

function App() {
  const [isConnected, setIsConnected] = useState(false)

  useEffect(() => {
    // Check if backend is available
    const checkBackend = async () => {
      try {
        const response = await fetch("http://localhost:8000/health")
        if (response.ok) {
          setIsConnected(true)
        }
      } catch (error) {
        console.error("Backend connection failed:", error)
        setIsConnected(false)
      }
    }

    checkBackend()
  }, [])

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>Medical Appointment Scheduling</h1>
          <p>HealthCare Plus Clinic</p>
        </div>
        <div className={`connection-status ${isConnected ? "connected" : "disconnected"}`}>
          {isConnected ? "✓ Connected" : "✗ Disconnected"}
        </div>
      </header>

      <main className="app-main">
        {isConnected ? (
          <ChatInterface />
        ) : (
          <div className="error-message">
            <h2>Unable to Connect</h2>
            <p>Please make sure the backend server is running on http://localhost:8000</p>
            <p>
              To start the backend, run: <code>python -m backend.main</code>
            </p>
          </div>
        )}
      </main>

      <footer className="app-footer">
        <p>HealthCare Plus Clinic | Phone: +1-555-123-4567</p>
      </footer>
    </div>
  )
}

export default App

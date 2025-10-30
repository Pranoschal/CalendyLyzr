"use client"

import { useState, useRef, useEffect } from "react"
import axios from "axios"
import ChatMessage from "./ChatMessage"
import AppointmentConfirmation from "./AppointmentConfirmation"
import TimeSlotSelector from "./TimeSlotSelector"
import "../styles/ChatInterface.css"

const API_BASE_URL = "http://localhost:8000/api"

const ChatInterface = () => {
  const [messages, setMessages] = useState([])
  const [inputValue, setInputValue] = useState("")
  const [isLoading, setIsLoading] = useState(false)
  const [showSlots, setShowSlots] = useState(false)
  const [availableSlots, setAvailableSlots] = useState([])
  const [showConfirmation, setShowConfirmation] = useState(false)
  const [bookingData, setBookingData] = useState(null)
  const messagesEndRef = useRef(null)

  // Initialize with greeting
  useEffect(() => {
    const initializeChat = async () => {
      const greeting = {
        role: "assistant",
        content:
          "Hello! Welcome to HealthCare Plus Clinic. I'm here to help you schedule an appointment. What brings you in today?",
      }
      setMessages([greeting])
    }

    initializeChat()
  }, [])

  // Auto-scroll to bottom
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  const sendMessage = async (e) => {
    e.preventDefault()

    if (!inputValue.trim()) return

    // Add user message
    const userMessage = {
      role: "user",
      content: inputValue,
    }

    setMessages((prev) => [...prev, userMessage])
    setInputValue("")
    setIsLoading(true)

    try {
      const response = await axios.post(`${API_BASE_URL}/chat/message`, {
        message: inputValue,
        conversation_history: messages,
      })

      const { message, action, data } = response.data

      // Add assistant response
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: message,
        },
      ])

      // Handle actions
      if (action === "show_slots" && data && data.slots) {
        setAvailableSlots(data.slots)
        setShowSlots(true)
      } else if (action === "confirm_booking" && data) {
        setBookingData(data)
        setShowConfirmation(true)
      }
    } catch (error) {
      console.error("Error sending message:", error)
      const errorMessage = {
        role: "assistant",
        content: "Sorry, I encountered an error. Please try again.",
      }
      setMessages((prev) => [...prev, errorMessage])
    } finally {
      setIsLoading(false)
    }
  }

  const handleSlotSelection = async (slot) => {
    const slotMessage = `I'd like to book the ${slot.start_time} - ${slot.end_time} slot.`
    setInputValue(slotMessage)
    setShowSlots(false)

    // Auto-send the slot selection
    const userMessage = {
      role: "user",
      content: slotMessage,
    }

    setMessages((prev) => [...prev, userMessage])
    setIsLoading(true)

    try {
      const response = await axios.post(`${API_BASE_URL}/chat/message`, {
        message: slotMessage,
        conversation_history: [...messages, userMessage],
      })

      const { message, action, data } = response.data

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: message,
        },
      ])

      if (action === "confirm_booking" && data) {
        setBookingData(data)
        setShowConfirmation(true)
      }
    } catch (error) {
      console.error("Error selecting slot:", error)
    } finally {
      setIsLoading(false)
    }
  }

  const handleConfirmBooking = async (patientInfo) => {
    try {
      const bookingMessage = `Please confirm my appointment with the following details: Name: ${patientInfo.name}, Email: ${patientInfo.email}, Phone: ${patientInfo.phone}`

      const userMessage = {
        role: "user",
        content: bookingMessage,
      }

      setMessages((prev) => [...prev, userMessage])
      setShowConfirmation(false)

      const response = await axios.post(`${API_BASE_URL}/chat/message`, {
        message: bookingMessage,
        conversation_history: [...messages, userMessage],
      })

      const { message } = response.data

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: message,
        },
      ])
    } catch (error) {
      console.error("Error confirming booking:", error)
    }
  }

  const handleReset = async () => {
    try {
      await axios.post(`${API_BASE_URL}/chat/reset`)
      setMessages([
        {
          role: "assistant",
          content:
            "Hello! Welcome to HealthCare Plus Clinic. I'm here to help you schedule an appointment. What brings you in today?",
        },
      ])
      setShowSlots(false)
      setShowConfirmation(false)
      setAvailableSlots([])
      setBookingData(null)
    } catch (error) {
      console.error("Error resetting chat:", error)
    }
  }

  return (
    <div className="chat-container">
      <div className="chat-messages">
        {messages.map((msg, index) => (
          <ChatMessage key={index} message={msg} />
        ))}
        {isLoading && (
          <div className="message assistant-message loading">
            <div className="typing-indicator">
              <span></span>
              <span></span>
              <span></span>
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      {showSlots && availableSlots.length > 0 && (
        <TimeSlotSelector slots={availableSlots} onSelectSlot={handleSlotSelection} />
      )}

      {showConfirmation && bookingData && (
        <AppointmentConfirmation
          bookingData={bookingData}
          onConfirm={handleConfirmBooking}
          onCancel={() => setShowConfirmation(false)}
        />
      )}

      <form className="chat-input-form" onSubmit={sendMessage}>
        <input
          type="text"
          value={inputValue}
          onChange={(e) => setInputValue(e.target.value)}
          placeholder="Type your message..."
          disabled={isLoading}
          className="chat-input"
        />
        <button type="submit" disabled={isLoading} className="send-button">
          {isLoading ? "Sending..." : "Send"}
        </button>
        <button type="button" onClick={handleReset} className="reset-button" title="Start new conversation">
          Reset
        </button>
      </form>
    </div>
  )
}

export default ChatInterface

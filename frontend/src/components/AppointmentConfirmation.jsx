"use client"

import { useState } from "react"
import "../styles/AppointmentConfirmation.css"

const AppointmentConfirmation = ({ bookingData, onConfirm, onCancel }) => {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    phone: "",
  })

  const [errors, setErrors] = useState({})

  const validateForm = () => {
    const newErrors = {}

    if (!formData.name.trim()) {
      newErrors.name = "Name is required"
    }

    if (!formData.email.trim()) {
      newErrors.email = "Email is required"
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(formData.email)) {
      newErrors.email = "Invalid email format"
    }

    if (!formData.phone.trim()) {
      newErrors.phone = "Phone number is required"
    } else if (!/^\d{10,}$/.test(formData.phone.replace(/\D/g, ""))) {
      newErrors.phone = "Invalid phone number"
    }

    setErrors(newErrors)
    return Object.keys(newErrors).length === 0
  }

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }))
    // Clear error for this field
    if (errors[name]) {
      setErrors((prev) => ({
        ...prev,
        [name]: "",
      }))
    }
  }

  const handleSubmit = (e) => {
    e.preventDefault()

    if (validateForm()) {
      onConfirm(formData)
      setFormData({ name: "", email: "", phone: "" })
    }
  }

  return (
    <div className="confirmation-overlay">
      <div className="confirmation-modal">
        <div className="confirmation-header">
          <h2>Confirm Your Appointment</h2>
          <button className="close-button" onClick={onCancel}>
            ×
          </button>
        </div>

        <div className="confirmation-details">
          <div className="detail-section">
            <h3>Appointment Details</h3>
            <div className="detail-item">
              <span className="label">Type:</span>
              <span className="value">{bookingData.appointment_type?.replace(/_/g, " ").toUpperCase()}</span>
            </div>
            <div className="detail-item">
              <span className="label">Date:</span>
              <span className="value">{bookingData.date}</span>
            </div>
            <div className="detail-item">
              <span className="label">Time:</span>
              <span className="value">{bookingData.time}</span>
            </div>
            <div className="detail-item">
              <span className="label">Reason:</span>
              <span className="value">{bookingData.reason}</span>
            </div>
          </div>

          <form className="confirmation-form" onSubmit={handleSubmit}>
            <h3>Your Information</h3>

            <div className="form-group">
              <label htmlFor="name">Full Name *</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleChange}
                placeholder="John Doe"
                className={errors.name ? "error" : ""}
              />
              {errors.name && <span className="error-message">{errors.name}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="email">Email Address *</label>
              <input
                type="email"
                id="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="john@example.com"
                className={errors.email ? "error" : ""}
              />
              {errors.email && <span className="error-message">{errors.email}</span>}
            </div>

            <div className="form-group">
              <label htmlFor="phone">Phone Number *</label>
              <input
                type="tel"
                id="phone"
                name="phone"
                value={formData.phone}
                onChange={handleChange}
                placeholder="(555) 123-4567"
                className={errors.phone ? "error" : ""}
              />
              {errors.phone && <span className="error-message">{errors.phone}</span>}
            </div>

            <div className="form-actions">
              <button type="button" className="cancel-button" onClick={onCancel}>
                Cancel
              </button>
              <button type="submit" className="confirm-button">
                Confirm Appointment
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  )
}

export default AppointmentConfirmation

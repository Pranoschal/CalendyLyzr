"use client"
import "../styles/TimeSlotSelector.css"

const TimeSlotSelector = ({ slots, onSelectSlot }) => {
  return (
    <div className="time-slot-selector">
      <div className="slots-header">
        <h3>Available Time Slots</h3>
        <p>Please select a time that works best for you:</p>
      </div>

      <div className="slots-grid">
        {slots.map((slot, index) => (
          <button
            key={index}
            className={`slot-button ${slot.available ? "available" : "unavailable"}`}
            onClick={() => onSelectSlot(slot)}
            disabled={!slot.available}
          >
            <div className="slot-time">{slot.start_time}</div>
            <div className="slot-duration">
              {slot.start_time} - {slot.end_time}
            </div>
          </button>
        ))}
      </div>
    </div>
  )
}

export default TimeSlotSelector

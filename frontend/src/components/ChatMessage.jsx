import "../styles/ChatMessage.css"

const ChatMessage = ({ message }) => {
  const isUser = message.role === "user"

  return (
    <div className={`message ${isUser ? "user-message" : "assistant-message"}`}>
      <div className="message-content">{message.content}</div>
    </div>
  )
}

export default ChatMessage

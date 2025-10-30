import type React from "react"
import type { Metadata } from "next"
import "@/styles/globals.css" // Import globals.css here

export const metadata: Metadata = {
  title: "Medical Appointment Scheduling Agent",
  description: "Intelligent conversational agent for scheduling medical appointments",
    generator: 'v0.app'
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}

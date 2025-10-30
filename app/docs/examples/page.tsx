export default function ExamplesPage() {
  return (
    <main className="min-h-screen bg-gray-50">
      <header className="bg-white shadow">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <h1 className="text-3xl font-bold text-gray-900">Conversation Examples</h1>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        <div className="space-y-8">
          {/* Example 1 */}
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Example 1: Successful Booking</h2>
            <div className="space-y-3 text-sm">
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">I need to see the doctor</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">I'd be happy to help! What's the main reason for your visit?</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">I've been having headaches</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">
                  I recommend a general consultation (30 minutes). When would you like to come in?
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">Afternoon this week</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">
                  Here are available slots: Tomorrow 2:00 PM, Wednesday 3:30 PM, Thursday 1:00 PM, Friday 2:30 PM
                </div>
              </div>
            </div>
          </div>

          {/* Example 2 */}
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Example 2: FAQ During Booking</h2>
            <div className="space-y-3 text-sm">
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">I want to book an appointment</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">What brings you in today?</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">What insurance do you accept?</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">
                  We accept Blue Cross, Aetna, Cigna, UnitedHealthcare, and Medicare. Do you have one of these?
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">Yes, Blue Cross. Now let me schedule a checkup</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">Perfect! When would you like to come in?</div>
              </div>
            </div>
          </div>

          {/* Example 3 */}
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4">Example 3: No Available Slots</h2>
            <div className="space-y-3 text-sm">
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">Can I see the doctor today?</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">
                  Unfortunately, we don't have availability today. However, I have several options for tomorrow: 9:00
                  AM, 11:30 AM, 2:00 PM. Would any work?
                </div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-blue-600">User:</div>
                <div className="text-gray-700">Is there a waitlist?</div>
              </div>
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-20 font-semibold text-green-600">Agent:</div>
                <div className="text-gray-700">
                  We don't have a formal waitlist, but call +1-555-123-4567 for last-minute cancellations.
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="bg-blue-50 border-l-4 border-blue-500 p-6 rounded-lg mt-8">
          <p className="text-blue-900">
            For more conversation examples and edge case handling, see the CONVERSATION_EXAMPLES.md file in the project
            root.
          </p>
        </div>
      </div>
    </main>
  )
}

# agents/companion_agent.py

class CompanionAgent:
    def send_reminders(self, patients):
        for p in patients:
            print(f"💬 Sending reminder to {p['name']} about medication and follow-up visit.")

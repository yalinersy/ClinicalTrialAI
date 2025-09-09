import random

class AdverseEventAgent:
    def monitor(self, patients):
        monitored = []
        for p in patients:
            # Simulate 20% chance of adverse event
            has_event = random.random() < 0.2
            monitored.append({**p, "adverse_event": has_event})
            if has_event:
                print(f"⚠️ Adverse event detected for {p['name']}")
            else:
                print(f"✅ No adverse event for {p['name']}")
        return monitored

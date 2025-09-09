import matplotlib.pyplot as plt

class VisualizationAgent:
    def plot_results(self, patients, alerts):
        # Recruitment count
        total_patients = len(patients)
        adverse_events = len(alerts)
        safe_patients = total_patients - adverse_events

        # --- Pie Chart: Safety vs Adverse Events ---
        labels = ['No Adverse Events', 'Adverse Events']
        sizes = [safe_patients, adverse_events]
        colors = ['#4CAF50', '#FF5252']

        plt.figure(figsize=(6,6))
        plt.pie(sizes, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
        plt.title("Patient Safety Distribution in Clinical Trial")
        plt.savefig("safety_distribution.png")
        plt.show()

        # --- Bar Chart: Recruitment vs Adverse ---
        plt.figure(figsize=(6,4))
        plt.bar(['Total Patients', 'Adverse Events'], [total_patients, adverse_events], color=['#2196F3','#FF9800'])
        plt.title("Clinical Trial Outcomes")
        plt.ylabel("Count")
        plt.savefig("trial_outcomes.png")
        plt.show()

        print("📊 VisualizationAgent: Charts saved as 'safety_distribution.png' and 'trial_outcomes.png'")

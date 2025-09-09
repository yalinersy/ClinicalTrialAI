# orchestrator.py
from recruitment import RecruitmentAgent
from engagement import PatientEngagementAgent
from adverse_event import AdverseEventMonitor
from regulatory import RegulatoryReportAgent
from database import add_patient, update_adverse_event, get_all_patients

class ClinicalTrialOrchestrator:
    def __init__(self):
        self.recruitment = RecruitmentAgent()
        self.engagement = PatientEngagementAgent()
        self.monitor = AdverseEventMonitor()
        self.reporter = RegulatoryReportAgent()

    def run_trial(self):
        print("\n=== Clinical Trial Orchestrator Started ===\n")

        # Step 1: Recruit Patients
        patients = self.recruitment.recruit()
        print(f"👥 Recruited patients: {[p['name'] for p in patients]}")

        # Save to database
        for p in patients:
            add_patient(p["id"], p["name"], p["age"], p["adverse_event"])

        # Step 2: Engagement (Send Reminders)
        for p in patients:
            self.engagement.send_reminder(p)

        # Step 3: Monitor Adverse Events (simulate detection)
        for p in patients:
            if p["name"] == "Diana":  # just simulating 1 adverse event
                p["adverse_event"] = True
                update_adverse_event(p["id"], True)
                print(f"⚠️ Adverse event detected for {p['name']}")

        # Step 4: Generate Regulatory Report
        all_patients = get_all_patients()
        report = self.reporter.generate_report(all_patients)
        print("\n📊 Regulatory Report Generated:")
        print(report)


if __name__ == "__main__":
    orchestrator = ClinicalTrialOrchestrator()
    orchestrator.run_trial()

import json

class RegulatoryAgent:
    def __init__(self):
        pass

    def generate_report(self, patients, alerts):
        print("\n📑 Generating regulatory compliance report...")
        report = {
            "total_patients": len(patients),
            "alerts": alerts,
            "status": "Submitted to Regulatory Authority"
        }

        # Save to JSON file
        with open("regulatory_report.json", "w") as f:
            json.dump(report, f, indent=4)

        print(f"📋 Report Summary: {report}")
        print("💾 Report saved as regulatory_report.json")
        return report

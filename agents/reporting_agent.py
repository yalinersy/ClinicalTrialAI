class ReportingAgent:
    def generate(self, submission_result):
        report = (
            f"📊 Clinical Trial Report\n"
            f"Patients processed: {submission_result['count']}\n"
            f"Submission status: {submission_result['status']}\n"
        )
        print(report)
        return report

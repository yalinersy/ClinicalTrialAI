class RecruitmentAgent:
    def __init__(self):
        # Example patient pool
        self.candidates = [
            {"id": 1, "name": "Alice", "age": 34},
            {"id": 2, "name": "Bob", "age": 45},
            {"id": 3, "name": "Charlie", "age": 29},
            {"id": 4, "name": "Diana", "age": 52},
            {"id": 5, "name": "Ethan", "age": 40},
        ]

    def recruit(self, criteria):
        results = self.candidates
        if "age" in criteria:
            cond = criteria["age"]
            if cond.startswith(">"):
                results = [p for p in results if p["age"] > int(cond[1:])]
            elif cond.startswith("<"):
                results = [p for p in results if p["age"] < int(cond[1:])]
            else:
                results = [p for p in results if p["age"] == int(cond)]
        print(f"👥 Recruited patients: {[p['name'] for p in results]}")
        return results

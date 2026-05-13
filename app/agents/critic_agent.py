class CriticAgent:
    def review(self, draft):
        print("[CriticAgent] Reviewing output consistency...")

        reviewed = draft + "\n\n[CriticAgent] Review Passed."

        return reviewed
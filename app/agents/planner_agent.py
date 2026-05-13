class PlannerAgent:
    def build_task_graph(self, user_query):
        tasks = [
            "retrieve_papers",
            "analyze_methods",
            "design_network",
            "write_paper",
            "review_output"
        ]
        print(f"[PlannerAgent] Planned tasks for: {user_query}")
        return tasks
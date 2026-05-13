class RetrieverAgent:
    def retrieve(self, query):
        print(f"[RetrieverAgent] Retrieving documents for: {query}")

        mock_docs = [
            "Cross-modal detection paper A",
            "Infrared-visible fusion paper B",
            "Agent reasoning paper C"
        ]

        return mock_docs
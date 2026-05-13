from agents.planner_agent import PlannerAgent
from agents.retriever_agent import RetrieverAgent
from agents.reasoning_agent import ReasoningAgent
from agents.writer_agent import WriterAgent
from agents.critic_agent import CriticAgent

def main():
    user_query = input("Enter your research task: ")

    planner = PlannerAgent()
    retriever = RetrieverAgent()
    reasoning = ReasoningAgent()
    writer = WriterAgent()
    critic = CriticAgent()

    tasks = planner.build_task_graph(user_query)

    papers = retriever.retrieve(user_query)
    reasoning_output = reasoning.analyze(user_query, papers)
    draft = writer.write(reasoning_output)
    final_output = critic.review(draft)

    print("\n===== FINAL OUTPUT =====\n")
    print(final_output)

if __name__ == "__main__":
    main()
from agent.agent import build_agent


def run():
    print("=" * 60)
    print("  Multi-Tool AI Agent — Powered by Ollama + LangChain")
    print("=" * 60)

    agent = build_agent()

    test_queries = [
        "What is 25 * 48 + 100?",
        "Greet Anshul",
        "How many words are in this sentence: The quick brown fox jumps over the lazy dog",
    ]

    for query in test_queries:
        print(f"\n Query: {query}")
        print("-" * 40)
        try:
            result = agent.invoke({"input": query})
            print(f"Final Answer: {result['output']}")
        except Exception as e:
            print(f"Error: {e}")
        print("=" * 60)


if __name__ == "__main__":
    run()
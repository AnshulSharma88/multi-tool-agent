# Multi-Tool AI Agent

A minimal agentic AI system built with LangChain's tool calling framework.
The agent autonomously decides which tool to use to answer questions and provides
final answers based on tool results.

## Concepts Demonstrated
- Tool calling agent architecture
- Custom tool definition with @tool decorator
- Local LLM integration (Ollama + Llama 3.1)
- AgentExecutor with verbose reasoning trace
- No API keys required - runs completely locally

## Tools Available
| Tool        | Description                        |
|-------------|------------------------------------|
| calculator  | Evaluates math expressions         |
| greet_user  | Returns a personalized greeting    |
| word_counter| Counts words in text               |

## Prerequisites

1. **Install Ollama**: Download from [ollama.ai](https://ollama.ai)
2. **Pull the model**:
   ```bash
   ollama pull llama3.1
   ```
3. **Start Ollama server**:
   ```bash
   ollama serve
   ```

## How to Run

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the agent**:
   ```bash
   python main.py
   ```

## Example Output

```
============================================================
  Multi-Tool AI Agent — Powered by Ollama + LangChain
============================================================

Query: What is 25 * 48 + 100?
----------------------------------------
Final Answer: The result of the expression 25 * 48 + 100 is 1300.

Query: Greet Anshul
----------------------------------------
Final Answer: Hello, Anshul! Welcome. How can I assist you today?

Query: How many words are in this sentence: The quick brown fox jumps over the lazy dog
----------------------------------------
Final Answer: In the given sentence, there are 9 words
```

## Architecture

- **LLM**: Llama 3.1 via Ollama (local inference)
- **Framework**: LangChain with tool calling agents
- **Tools**: Custom Python functions decorated with @tool
- **Execution**: AgentExecutor manages the tool calling loop